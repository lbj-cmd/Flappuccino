import json
import os
from event_bus import event_bus

class Achievement:
    def __init__(self, id, name, description, condition, reward=0):
        self.id = id
        self.name = name
        self.description = description
        self.condition = condition
        self.reward = reward
        self.completed = False
        self.progress = 0

class AchievementSystem:
    _instance = None
    _achievements = None
    _cumulative_data = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._achievements = None
            cls._instance._cumulative_data = None
            cls._instance._save_file = "achievements.json"
            cls._instance._define_achievements()
            cls._instance._load_achievements()
            cls._instance._setup_event_listeners()
        return cls._instance

    def _get_achievement_definitions(self):
        # Return all achievement definitions
        return [
            {'id': 1, 'name': '初来乍到', 'description': '完成第一次游戏', 'condition': lambda data: data.get('game_over', False)},
            {'id': 2, 'name': '跳跃新手', 'description': '累计跳跃10次', 'condition': lambda data: data.get('flaps', 0) >= 10},
            {'id': 3, 'name': '跳跃达人', 'description': '累计跳跃50次', 'condition': lambda data: data.get('flaps', 0) >= 50},
            {'id': 4, 'name': '跳跃大师', 'description': '累计跳跃100次', 'condition': lambda data: data.get('flaps', 0) >= 100},
            {'id': 5, 'name': '持续飞行', 'description': '存活30秒', 'condition': lambda data: data.get('survival_time', 0) >= 30},
            {'id': 6, 'name': '飞行专家', 'description': '存活60秒', 'condition': lambda data: data.get('survival_time', 0) >= 60},
            {'id': 7, 'name': '飞行传奇', 'description': '存活100秒', 'condition': lambda data: data.get('survival_time', 0) >= 100},
            {'id': 8, 'name': '豆豆收集者', 'description': '收集100个豆', 'condition': lambda data: data.get('beans_collected', 0) >= 100},
            {'id': 9, 'name': '豆豆收藏家', 'description': '收集500个豆', 'condition': lambda data: data.get('beans_collected', 0) >= 500},
            {'id': 10, 'name': '豆豆大亨', 'description': '收集1000个豆', 'condition': lambda data: data.get('beans_collected', 0) >= 1000},
            {'id': 11, 'name': '高速飞行', 'description': '达到速度10', 'condition': lambda data: data.get('speed', 0) >= 10},
            {'id': 12, 'name': '超速飞行', 'description': '达到速度20', 'condition': lambda data: data.get('speed', 0) >= 20},
            {'id': 13, 'name': '极限飞行', 'description': '达到速度30', 'condition': lambda data: data.get('speed', 0) >= 30},
            {'id': 14, 'name': '高空探索', 'description': '达到高度500', 'condition': lambda data: data.get('height', 0) >= 500},
            {'id': 15, 'name': '太空漫步', 'description': '达到高度1000', 'condition': lambda data: data.get('height', 0) >= 1000},
            {'id': 16, 'name': '星际旅行', 'description': '达到高度2000', 'condition': lambda data: data.get('height', 0) >= 2000},
            {'id': 17, 'name': '连续跳跃', 'description': '连续跳跃10次', 'condition': lambda data: data.get('consecutive_flaps', 0) >= 10},
            {'id': 18, 'name': '完美连续', 'description': '连续跳跃20次', 'condition': lambda data: data.get('consecutive_flaps', 0) >= 20},
            {'id': 19, 'name': '不死之身', 'description': '不损失生命值存活60秒', 'condition': lambda data: data.get('survival_time_no_damage', 0) >= 60},
            {'id': 20, 'name': '游戏主宰', 'description': '完成所有成就', 'condition': lambda data: sum(1 for ach in self._achievements if ach.completed) >= 19}
        ]

    def _define_achievements(self):
        # Only define achievements if they haven't been defined yet
        if self._achievements is None:
            self._achievements = []
            self._cumulative_data = {}
            for def_data in self._get_achievement_definitions():
                ach = Achievement(def_data['id'], def_data['name'], def_data['description'], def_data['condition'])
                self._achievements.append(ach)

    def _load_achievements(self):
        # Load saved achievements
        if os.path.exists(self._save_file):
            with open(self._save_file, 'r') as f:
                saved_data = json.load(f)
                # If no achievements are defined yet, create them from saved data
                if self._achievements is None:
                    self._achievements = []
                    self._cumulative_data = {}
                    for saved_ach in saved_data:
                        # Find the achievement definition by id
                        achievement_def = next((d for d in self._get_achievement_definitions() if d['id'] == saved_ach['id']), None)
                        if achievement_def:
                            ach = Achievement(achievement_def['id'], achievement_def['name'], achievement_def['description'], achievement_def['condition'])
                            ach.completed = saved_ach['completed']
                            ach.progress = saved_ach.get('progress', 0)
                            self._achievements.append(ach)
                else:
                    # Update existing achievements with saved data
                    for ach in self._achievements:
                        saved_ach = next((s for s in saved_data if s['id'] == ach.id), None)
                        if saved_ach:
                            ach.completed = saved_ach['completed']
                            ach.progress = saved_ach.get('progress', 0)

    def _setup_event_listeners(self):
        event_bus.subscribe('game_event', self._handle_game_event)

    def _handle_game_event(self, **kwargs):
        # Update cumulative data
        for key, value in kwargs.items():
            if key in self._cumulative_data:
                if key == 'consecutive_flaps':
                    # Reset consecutive flaps if not jumping
                    if value == 0:
                        self._cumulative_data[key] = 0
                    else:
                        self._cumulative_data[key] = max(self._cumulative_data.get(key, 0), value)
                else:
                    self._cumulative_data[key] = max(self._cumulative_data.get(key, 0), value)
            else:
                self._cumulative_data[key] = value
        
        # Update achievement progress
        for ach in self._achievements:
            if not ach.completed:
                if ach.condition(self._cumulative_data):
                    ach.completed = True
                    event_bus.publish('achievement_unlocked', achievement=ach)
                    self._save_achievements()

    def _save_achievements(self):
        saved_data = []
        for ach in self._achievements:
            saved_data.append({
                'id': ach.id,
                'name': ach.name,
                'description': ach.description,
                'completed': ach.completed,
                'progress': ach.progress
            })
        with open(self._save_file, 'w') as f:
            json.dump(saved_data, f, indent=2)

    def get_achievements(self):
        return self._achievements

# Global achievement system instance
achievement_system = AchievementSystem()