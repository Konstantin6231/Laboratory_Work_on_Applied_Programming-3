import random

class TestModel:
    
    def __init__(self, settings):
        self.settings = settings
        self.current_sequence = []
        self.user_input = ""
        self.test_in_progress = False
        self.current_number_index = 0
    
    def generate_sequence(self):
        sequence = []
        for _ in range(self.settings['sequence_length']):
            number = ''.join(str(random.randint(0, 9)) 
                           for _ in range(self.settings['digits_per_number']))
            sequence.append(number)
        return sequence
    
    def start_test(self):
        self.current_sequence = self.generate_sequence()
        self.user_input = ""
        self.test_in_progress = True
        self.current_number_index = 0
        return self.current_sequence
    
    def get_current_number(self):
        if self.current_number_index < len(self.current_sequence):
            return self.current_sequence[self.current_number_index]
        return None
    
    def next_number(self):
        if self.current_number_index < len(self.current_sequence):
            self.current_number_index += 1
            return True
        return False
    
    def is_last_number(self):
        return self.current_number_index >= len(self.current_sequence)
    
    def finish_display(self):
        self.test_in_progress = False
    
    def check_answer(self, user_answer):
        user_numbers = user_answer.strip().split()
        correct_numbers = self.current_sequence
        
        comparison = []
        max_len = max(len(user_numbers), len(correct_numbers))
        
        for i in range(max_len):
            correct_num = correct_numbers[i] if i < len(correct_numbers) else None
            user_num = user_numbers[i] if i < len(user_numbers) else None
            is_match = (correct_num == user_num) if (correct_num and user_num) else False
            
            comparison.append({
                'position': i + 1,
                'correct': correct_num,
                'user': user_num,
                'match': is_match
            })
        
        correct_count = sum(1 for item in comparison if item['match'])
        total_count = len(correct_numbers)
        is_completely_correct = (user_numbers == correct_numbers)
        
        return {
            'comparison': comparison,
            'correct_count': correct_count,
            'total_count': total_count,
            'is_completely_correct': is_completely_correct,
            'percentage': (correct_count / total_count * 100) if total_count > 0 else 0,
            'correct_sequence': ' '.join(correct_numbers),
            'user_sequence': ' '.join(user_numbers)
        }