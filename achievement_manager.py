import json
import os
from event_bus import EventBus

class AchievementManager:
    _instance = None
    _achievements = []
    _completed_achievements = set()
    _achievement_data_path = 'data/achievements.json'

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AchievementManager, cls).__new__(cls)
            cls._instance._initialize_achievements()
            cls._instance._load_achievement_data()
            cls._instance._setup_event_listeners()
        return cls._instance

    def _initialize_achievements(self):
        self._achievements = [
            {"id": 1, "name": "新手起步", "description": "完成第一次跳跃", "condition": lambda data: data.get('event_type') == 'jump' and data.get('count', 0) >= 1},
            {"id": 2, "name": "连续跳跃达人", "description": "连续跳跃10次", "condition": lambda data: data.get('event_type') == 'jump_streak' and data.get('streak', 0) >= 10},
            {"id": 3, "name": "长跑健将", "description": "存活10秒", "condition": lambda data: data.get('event_type') == 'survival_time' and data.get('time', 0) >= 10},
            {"id": 4, "name": "豆豆收藏家", "description": "收集10个豆", "condition": lambda data: data.get('event_type') == 'bean_collect' and data.get('total', 0) >= 10},
            {"id": 5, "name": "高空探险", "description": "达到100米高度", "condition": lambda data: data.get('event_type') == 'height' and data.get('height', 0) >= 100},
            {"id": 6, "name": "跳跃大师", "description": "累计跳跃100次", "condition": lambda data: data.get('event_type') == 'jump' and data.get('total', 0) >= 100},
            {"id": 7, "name": "幸运儿", "description": "连续收集5个豆", "condition": lambda data: data.get('event_type') == 'bean_streak' and data.get('streak', 0) >= 5},
            {"id": 8, "name": "极速飞行", "description": "达到最高速度", "condition": lambda data: data.get('event_type') == 'max_speed' and data.get('speed', 0) >= 5},
            {"id": 9, "name": "生存专家", "description": "存活50秒", "condition": lambda data: data.get('event_type') == 'survival_time' and data.get('time', 0) >= 50},
            {"id": 10, "name": "百万富翁", "description": "收集50个豆", "condition": lambda data: data.get('event_type') == 'bean_collect' and data.get('total', 0) >= 50},
            {"id": 11, "name": "极限高度", "description": "达到500米高度", "condition": lambda data: data.get('event_type') == 'height' and data.get('height', 0) >= 500},
            {"id": 12, "name": "跳跃传奇", "description": "累计跳跃500次", "condition": lambda data: data.get('event_type') == 'jump' and data.get('total', 0) >= 500},
            {"id": 13, "name": "连续跳跃之神", "description": "连续跳跃20次", "condition": lambda data: data.get('event_type') == 'jump_streak' and data.get('streak', 0) >= 20},
            {"id": 14, "name": "钻石收藏家", "description": "收集100个豆", "condition": lambda data: data.get('event_type') == 'bean_collect' and data.get('total', 0) >= 100},
            {"id": 15, "name": "万米高空", "description": "达到1000米高度", "condition": lambda data: data.get('event_type') == 'height' and data.get('height', 0) >= 1000},
            {"id": 16, "name": "跳跃世界纪录", "description": "累计跳跃1000次", "condition": lambda data: data.get('event_type') == 'jump' and data.get('total', 0) >= 1000},
            {"id": 17, "name": "不朽传奇", "description": "存活100秒", "condition": lambda data: data.get('event_type') == 'survival_time' and data.get('time', 0) >= 100},
            {"id": 18, "name": "连续跳跃极限", "description": "连续跳跃30次", "condition": lambda data: data.get('event_type') == 'jump_streak' and data.get('streak', 0) >= 30},
            {"id": 19, "name": "豆神", "description": "收集200个豆", "condition": lambda data: data.get('event_type') == 'bean_collect' and data.get('total', 0) >= 200},
            {"id": 20, "name": "太空漫步", "description": "达到2000米高度", "condition": lambda data: data.get('event_type') == 'height' and data.get('height', 0) >= 2000},
        ]

    def _setup_event_listeners(self):
        event_bus = EventBus()
        event_bus.subscribe('game_event', self._check_achievements)

    def _check_achievements(self, data):
        for achievement in self._achievements:
            if achievement['id'] not in self._completed_achievements:
                if achievement['condition'](data):
                    self._complete_achievement(achievement)

    def _complete_achievement(self, achievement):
        self._completed_achievements.add(achievement['id'])
        self._save_achievement_data()
        event_bus = EventBus()
        event_bus.publish('achievement_unlocked', achievement)

    def _load_achievement_data(self):
        if os.path.exists(self._achievement_data_path):
            try:
                with open(self._achievement_data_path, 'r') as f:
                    data = json.load(f)
                    self._completed_achievements = set(data.get('completed_achievements', []))
            except Exception as e:
                print(f"Error loading achievement data: {e}")
                self._completed_achievements = set()
        else:
            self._completed_achievements = set()

    def _save_achievement_data(self):
        data = {
            'completed_achievements': list(self._completed_achievements)
        }
        try:
            with open(self._achievement_data_path, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error saving achievement data: {e}")

    def get_completed_achievements(self):
        return self._completed_achievements

    def get_achievement_by_id(self, achievement_id):
        for achievement in self._achievements:
            if achievement['id'] == achievement_id:
                return achievement
        return None