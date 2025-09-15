"""
เขียนโปรแกรมหาจำนวนเลข 0 ที่ออยู่ติดกันหลังสุดของค่า factorial โดยห้ามใช้ function from math

[Input]
number: as an integer

[Output]
count: count of tailing zero as an integer

[Example 1]
input = 7
output = 1

[Example 2]
input = -10
output = number can not be negative
"""


class Solution:

    def find_tailing_zeroes(self, number: int) -> int | str:
        if number < 0:
            return "number can not be negative"
        elif number == 0:
            return 1
        else:
            # factorial
            result = 1
            for i in range(2, number + 1):
                result *= i
            
            # find_tailing_zeroes
            count = 0
            while result % 10 == 0:
                count += 1
                result //= 10
            return count


if __name__ == "__main__":
    number = int(input())
    solution = Solution()
    print(solution.find_tailing_zeroes(number))