class Statistics:
    
    def __init__(self):
        self.total_tests = 0
        self.correct_answers = 0
        self.best_score = 0
    
    def add_result(self, is_correct, sequence_length):
        self.total_tests += 1
        if is_correct:
            self.correct_answers += 1
            if sequence_length > self.best_score:
                self.best_score = sequence_length
    
    def get_success_rate(self):
        if self.total_tests == 0:
            return 0
        return (self.correct_answers / self.total_tests) * 100
    
    def get_stats_text(self):
        success_rate = self.get_success_rate()
        return (f"Статистика: {self.total_tests} тестов | "
                f"{success_rate:.1f}% успеха | "
                f"Лучший результат: {self.best_score} чисел")
    
    def reset(self):
        self.total_tests = 0
        self.correct_answers = 0
        self.best_score = 0