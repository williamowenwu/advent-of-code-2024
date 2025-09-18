"""
The unusual data (your puzzle input) consists of many reports, one report per line. Each report is a list of numbers called levels that are separated by spaces. For example:

7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9
This example data contains six reports each containing five levels.

The engineers are trying to figure out which reports are safe. The Red-Nosed reactor safety systems can only tolerate levels that are either gradually increasing or gradually decreasing. So, a report only counts as safe if both of the following are true:

The levels are either all increasing or all decreasing.
Any two adjacent levels differ by at least one and at most three.
In the example above, the reports can be found safe or unsafe by checking those rules:

7 6 4 2 1: Safe because the levels are all decreasing by 1 or 2.
1 2 7 8 9: Unsafe because 2 7 is an increase of 5.
9 7 6 2 1: Unsafe because 6 2 is a decrease of 4.
1 3 2 4 5: Unsafe because 1 3 is increasing but 3 2 is decreasing.
8 6 4 4 1: Unsafe because 4 4 is neither an increase or a decrease.
1 3 6 7 9: Safe because the levels are all increasing by 1, 2, or 3.
So, in this example, 2 reports are safe.

Analyze the unusual data from the engineers. How many reports are safe?
"""
def question_one(filepath: str):
    with open(filepath) as file:
        count = 0
        for line in file:
            nums = [int(num) for num in line.split()]
            diffs = [nums[i] - nums[i-1] for i in range(1, len(nums))]
            if nums[0] > nums[1]:
                # decreasing
                for i,num in enumerate(diffs):
                    if num >= 0 or abs(num) > 3:
                        break
                    if i == len(diffs)-1:
                        count+=1
            elif nums[0] < nums[1]:
                # increasing
                for i,num in enumerate(diffs):
                    if num <= 0 or abs(num) > 3:
                        break
                    if i == len(diffs)-1:
                        count+=1
            else:
                continue
        print(f'Total Safe Levels: {count}')

# optimized version with help from claude/chatGPT
def question_one_optimized(filepath: str):
    with open(filepath) as file:
        count = 0
        for line in file:
            nums = [int(num) for num in line.split()]
            # either upward or downard
            direction = 1 if nums[1] - nums[0] > 0 else -1
 
            # 1) [2 7]    7 - 2 = 5 ==> 5 * 1 = 5 (this works bc it stays within range, but its larger than 3) 
            # 2) [5 4]    4 - 5 = -1 ==> -1 * -1 = 1 (this works bc it stays within range) 
            # 3) [5 4 8]   8 - 4 = 4 ==> 4 * -1 = -4 (doesn't work, initially its going down so its -1 direction, but then then its increasing) 
            is_safe = True
            for i in range(1, len(nums)):
                dist = (nums[i] - nums[i-1]) * direction
                if not (1 <= dist <= 3): # outside the range
                    is_safe = False
                    break
            if is_safe:
                count+=1
        print(f'Total Safe Levels: {count}')

"""
The engineers are surprised by the low number of safe reports until they realize they forgot to tell you about the Problem Dampener.

The Problem Dampener is a reactor-mounted module that lets the reactor safety systems tolerate a single bad level in what would otherwise be a safe report. It's like the bad level never happened!

Now, the same rules apply as before, except if removing a single level from an unsafe report would make it safe, the report instead counts as safe.

More of the above example's reports are now safe:

    7 6 4 2 1: Safe without removing any level.
    1 2 7 8 9: Unsafe regardless of which level is removed.
    9 7 6 2 1: Unsafe regardless of which level is removed.
    1 3 2 4 5: Safe by removing the second level, 3. 2 -1 2 1 but why 3? w/o 3 it would be 1 2 4 5 and a diff of 1 2 1
    8 6 4 4 1: Safe by removing the third level, 4. diff = [-2, -2, 0, -3] w/o = [-2, -2, -3]
    1 3 6 7 9: Safe without removing any level.
    
Thanks to the Problem Dampener, 4 reports are actually safe!

Update your analysis by handling situations where the Problem Dampener can remove a single level from unsafe reports. How many reports are now safe?
"""

# 10 1 2 3 4
# -9 1 1 1

def question_two(filepath: str, allowed_levels = 0):
    with open(filepath) as file:
        count = 0
        for line in file:
            nums = [int(num) for num in line.split()]
            
            neg_count = pos_count = 0
            budget = allowed_levels
            for i in range(1, len(nums)):
                dist = (nums[i] - nums[i-1])
                if dist < 0:
                    neg_count += 1
                    if neg_count >= len(nums) - 1 - budget:
                        break
                elif dist > 0:
                    pos_count += 1
                    if pos_count >= len(nums) - 1 - budget:
                        break
                else:
                    budget -= 1
                    if budget < 0:
                        break
                    continue
                 
                if not (1 <= abs(dist) <= 4): # outside the range
                    budget -= 1
                    continue
            
            if budget >= 0:
                count+=1
        print(f'Total Safe Levels With Reactor: {count}')
    # Why am i struggling? because if you have something like 10 1 2 3 4, the direction which is set at the beginning, btwn 1-0 is wrong

def question_two_optimized(filepath: str): 
    with open(filepath) as file:
        count = 0
        for line in file:
            nums = [int(num) for num in line.split()]
            
            for i in range(len(nums)):
                copy = [num for j, num in enumerate(nums) if i != j]
                # either upward or downard
                direction = 1 if copy[1] - copy[0] > 0 else -1

                is_safe = True
                for i in range(1, len(copy)):
                    dist = (copy[i] - copy[i-1]) * direction
                    if not (1 <= dist <= 3): # outside the range
                        is_safe = False
                        break
                
                if is_safe:
                    count+=1
                    break
        print(f'Total Safe Levels: {count}')

if __name__ == "__main__":
   question_one('input.txt') 
   question_one_optimized('input.txt')
   question_two_optimized('input.txt')