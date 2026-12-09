import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "problem 1"))
from problem1 import calculate_min_letters, bucket_has_only_unique_letters

input = ''.join(Path(__file__).with_name('input.txt').read_text().splitlines())
print(input)

total_cost = 0

def bucket_has_only_unique_letters(bucket):
    unique_count = 0
    for key in bucket:
        set_of_letters = set(bucket[key])
        if len(set_of_letters) == 1:
            unique_count += 1
        elif len(set_of_letters) <= 2 and '?' in set_of_letters:
            unique_count += 1
    return unique_count == len(bucket)


def calculate_min_letters(word):
        current_min = 1
        while current_min <= len(word):
            bucket = {}
            for i in range(len(word)):
                bucket_index = i % current_min
                if bucket_index not in bucket:
                    bucket[bucket_index] = []
                bucket[bucket_index].append(word[i])
            if bucket_has_only_unique_letters(bucket):
                print(bucket, current_min, word)
                return current_min
                break
            current_min += 1


cost = calculate_min_letters(input)
total_cost += cost

print(total_cost)
