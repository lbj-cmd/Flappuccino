import json
import os
from event_bus import event_bus

class Achievement:
    def __init__(self, id, name, description, condition):
        self.id = id
        self.name = name
        self.description = description
        self.condition = condition
        self.completed = False
        self.progress = 0

class AchievementManager:
    def __init__(self):
        self.achievements = []
        self.load_achievements()
        self.setup_event_listeners()
    
    def load_achievements(self):
        # 定义20个成就
        self.achievements = [
            Achievement("first_jump", "首次跳跃", "完成第一次跳跃", lambda data: data.get('count', 0) == 1),
            Achievement("50_jumps", "跳跃达人", "连续跳跃50次", lambda data: data.get('count', 0) >= 50),
            Achievement("100_jumps", "跳跃大师", "连续跳跃100次", lambda data: data.get('count', 0) >= 100),
            Achievement("200_jumps", "跳跃宗师", "连续跳跃200次", lambda data: data.get('count', 0) >= 200),
            Achievement("500_jumps", "跳跃传奇", "连续跳跃500次", lambda data: data.get('count', 0) >= 500),
            Achievement("100_seconds", "持久生存", "存活100秒", lambda data: data.get('time', 0) >= 100),
            Achievement("300_seconds", "坚韧不拔", "存活300秒", lambda data: data.get('time', 0) >= 300),
            Achievement("600_seconds", "永恒守护者", "存活600秒", lambda data: data.get('time', 0) >= 600),
            Achievement("1000_seconds", "不朽传奇", "存活1000秒", lambda data: data.get('time', 0) >= 1000),
            Achievement("100_beans", "收集达人", "收集100个豆", lambda data: data.get('count', 0) >= 100),
            Achievement("500_beans", "收集大师", "收集500个豆", lambda data: data.get('count', 0) >= 500),
            Achievement("1000_beans", "收集宗师", "收集1000个豆", lambda data: data.get('count', 0) >= 1000),
            Achievement("5000_beans", "收集之王", "收集5000个豆", lambda data: data.get('count', 0) >= 5000),
            Achievement("10000_beans", "收集之神", "收集10000个豆", lambda data: data.get('count', 0) >= 10000),
            Achievement("high_score_100", "高分新秀", "达到100分", lambda data: data.get('score', 0) >= 100),
            Achievement("high_score_500", "高分达人", "达到500分", lambda data: data.get('score', 0) >= 500),
            Achievement("high_score_1000", "高分大师", "达到1000分", lambda data: data.get('score', 0) >= 1000),
            Achievement("high_score_5000", "高分传奇", "达到5000分", lambda data: data.get('score', 0) >= 5000),
            Achievement("upgrade_flap_5", "跳跃升级", "跳跃能力升级5次", lambda data: data.get('level', 0) >= 5),
            Achievement("upgrade_speed_5", "速度升级", "速度升级5次", lambda data: data.get('level', 0) >= 5),
            Achievement("upgrade_bean_3", "豆子升级", "豆子倍数升级3次", lambda data: data.get('level', 0) >= 3),
            Achievement("perfect_game", "完美游戏", "不收集任何豆子存活300秒", lambda data: data.get('beans', 0) == 0 and data.get('time', 0) >= 300),
            Achievement("ultimate_flapper", "终极飞手", "完成所有其他成就", lambda data: self.is_all_other_achievements_completed())
        ]
        
        # 加载已完成的成就
        self.load_completed_achievements()
    
    def setup_event_listeners(self):
        event_bus.subscribe('player_jump', self.on_jump)
        event_bus.subscribe('bean_collected', self.on_bean_collected)
        event_bus.subscribe('time_update', self.on_time_update)
        event_bus.subscribe('score_update', self.on_score_update)
        event_bus.subscribe('upgrade_purchased', self.on_upgrade_purchased)
    
    def on_jump(self, jump_count):
        self.check_achievement('first_jump', {'count': jump_count})
        self.check_achievement('50_jumps', {'count': jump_count})
        self.check_achievement('100_jumps', {'count': jump_count})
        self.check_achievement('200_jumps', {'count': jump_count})
        self.check_achievement('500_jumps', {'count': jump_count})
    
    def on_bean_collected(self, data):
        self.check_achievement('100_beans', data)
        self.check_achievement('500_beans', data)
        self.check_achievement('1000_beans', data)
        self.check_achievement('5000_beans', data)
        self.check_achievement('10000_beans', data)
    
    def on_time_update(self, data):
        self.check_achievement('100_seconds', data)
        self.check_achievement('300_seconds', data)
        self.check_achievement('600_seconds', data)
        self.check_achievement('1000_seconds', data)
        self.check_achievement('perfect_game', data)
    
    def on_score_update(self, data):
        self.check_achievement('high_score_100', data)
        self.check_achievement('high_score_500', data)
        self.check_achievement('high_score_1000', data)
        self.check_achievement('high_score_5000', data)
    
    def on_upgrade_purchased(self, data):
        if data.get('type') == 'flap':
            self.check_achievement('upgrade_flap_5', data)
        elif data.get('type') == 'speed':
            self.check_achievement('upgrade_speed_5', data)
        elif data.get('type') == 'bean':
            self.check_achievement('upgrade_bean_3', data)
    
    def check_achievement(self, achievement_id, data):
        for achievement in self.achievements:
            if achievement.id == achievement_id and not achievement.completed:
                if achievement.condition(data):
                    achievement.completed = True
                    event_bus.publish('achievement_unlocked', {
                        'id': achievement.id,
                        'name': achievement.name,
                        'description': achievement.description
                    })
                    self.save_completed_achievements()
    
    def is_all_other_achievements_completed(self):
        non_ultimate_achievements = [a for a in self.achievements if a.id != 'ultimate_flapper']
        return all(a.completed for a in non_ultimate_achievements)
    
    def load_completed_achievements(self):
        if os.path.exists('achievements.json'):
            with open('achievements.json', 'r') as f:
                completed_ids = json.load(f)
                for achievement in self.achievements:
                    if achievement.id in completed_ids:
                        achievement.completed = True
    
    def save_completed_achievements(self):
        completed_ids = [a.id for a in self.achievements if a.completed]
        with open('achievements.json', 'w') as f:
            json.dump(completed_ids, f)

# 创建全局成就管理器实例
achievement_manager = AchievementManager()