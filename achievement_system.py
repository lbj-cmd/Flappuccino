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
        self.completion_time = None

class AchievementSystem:
    def __init__(self):
        self.achievements = []
        self.stats = {
            'jumps': 0,
            'beans_collected': 0,
            'total_time': 0,
            'max_height': 0,
            'max_jump_streak': 0,
            'current_jump_streak': 0,
            'total_deaths': 0,
            'total_distance': 0
        }
        self.load_achievements()
        self.load_progress()
        self.setup_listeners()
    
    def load_achievements(self):
        # 创建20个成就
        self.achievements = [
            # 跳跃相关
            Achievement(1, "跳跃新手", "完成10次跳跃", lambda s: s['jumps'] >= 10),
            Achievement(2, "跳跃达人", "完成50次跳跃", lambda s: s['jumps'] >= 50),
            Achievement(3, "跳跃大师", "完成100次跳跃", lambda s: s['jumps'] >= 100),
            Achievement(4, "跳跃传奇", "完成500次跳跃", lambda s: s['jumps'] >= 500),
            Achievement(5, "连续跳跃者", "连续跳跃20次", lambda s: s['max_jump_streak'] >= 20),
            
            # 豆子收集相关
            Achievement(6, "豆子新手", "收集100个豆子", lambda s: s['beans_collected'] >= 100),
            Achievement(7, "豆子达人", "收集500个豆子", lambda s: s['beans_collected'] >= 500),
            Achievement(8, "豆子大师", "收集1000个豆子", lambda s: s['beans_collected'] >= 1000),
            Achievement(9, "豆子传奇", "收集5000个豆子", lambda s: s['beans_collected'] >= 5000),
            
            # 存活时间相关
            Achievement(10, "存活新手", "存活30秒", lambda s: s['total_time'] >= 30),
            Achievement(11, "存活达人", "存活60秒", lambda s: s['total_time'] >= 60),
            Achievement(12, "存活大师", "存活100秒", lambda s: s['total_time'] >= 100),
            Achievement(13, "存活传奇", "存活300秒", lambda s: s['total_time'] >= 300),
            
            # 高度相关
            Achievement(14, "高度新手", "达到500米", lambda s: s['max_height'] >= 500),
            Achievement(15, "高度达人", "达到1000米", lambda s: s['max_height'] >= 1000),
            Achievement(16, "高度大师", "达到5000米", lambda s: s['max_height'] >= 5000),
            Achievement(17, "高度传奇", "达到10000米", lambda s: s['max_height'] >= 10000),
            
            # 其他
            Achievement(18, "死亡先锋", "死亡10次", lambda s: s['total_deaths'] >= 10),
            Achievement(19, "距离达人", "总距离10000米", lambda s: s['total_distance'] >= 10000),
            Achievement(20, "全能玩家", "完成所有成就", lambda s: all(a.completed for a in self.achievements))
        ]
    
    def setup_listeners(self):
        # 监听游戏事件
        event_bus.subscribe('jump', self.on_jump)
        event_bus.subscribe('bean_collected', self.on_bean_collected)
        event_bus.subscribe('update', self.on_update)
        event_bus.subscribe('death', self.on_death)
        event_bus.subscribe('height_update', self.on_height_update)
    
    def on_jump(self):
        self.stats['jumps'] += 1
        self.stats['current_jump_streak'] += 1
        if self.stats['current_jump_streak'] > self.stats['max_jump_streak']:
            self.stats['max_jump_streak'] = self.stats['current_jump_streak']
        self.check_achievements()
    
    def on_bean_collected(self):
        self.stats['beans_collected'] += 1
        self.check_achievements()
    
    def on_update(self, dt):
        self.stats['total_time'] += dt / 60  # 转换为秒
        self.check_achievements()
    
    def on_death(self):
        self.stats['total_deaths'] += 1
        self.stats['current_jump_streak'] = 0
        self.check_achievements()
    
    def on_height_update(self, height):
        if height > self.stats['max_height']:
            self.stats['max_height'] = height
        self.check_achievements()
    
    def check_achievements(self):
        for achievement in self.achievements:
            if not achievement.completed and achievement.condition(self.stats):
                achievement.completed = True
                achievement.completion_time = self.stats['total_time']
                self.save_progress()
                event_bus.publish('achievement_unlocked', achievement=achievement)
    
    def load_progress(self):
        if os.path.exists('achievements.json'):
            try:
                with open('achievements.json', 'r') as f:
                    data = json.load(f)
                    # 恢复成就状态
                    for achievement in self.achievements:
                        if str(achievement.id) in data['achievements']:
                            achievement_data = data['achievements'][str(achievement.id)]
                            achievement.completed = achievement_data['completed']
                            achievement.completion_time = achievement_data['completion_time']
                    # 恢复统计数据
                    if 'stats' in data:
                        self.stats.update(data['stats'])
            except Exception as e:
                print(f"加载成就数据失败: {e}")
    
    def save_progress(self):
        try:
            data = {
                'achievements': {str(a.id): {
                    'completed': a.completed,
                    'completion_time': a.completion_time
                } for a in self.achievements},
                'stats': self.stats
            }
            with open('achievements.json', 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"保存成就数据失败: {e}")

# 创建全局成就系统实例
achievement_system = AchievementSystem()