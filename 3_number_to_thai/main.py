"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"
        elif number == 0:
            return "ศูนย์"
        elif number > 10_000_000:
            return "number can not more than 10,000,000"
        else:
            thai_num = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
            thai_unit = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]

            if number == 10_000_000:
                return "สิบล้าน"

            num_str = str(number)[::-1]
            num_text = ""
            for i in range(len(num_str)):
                digit = int(num_str[i])
                if digit != 0:
                    if i == 0 and digit == 1 and len(num_str) > 1:
                        num_text = "เอ็ด" + num_text
                    elif i == 1 and digit == 2:
                        num_text = "ยี่" + thai_unit[i] + num_text
                    elif i == 1 and digit == 1:
                        num_text = thai_unit[i] + num_text
                    else:
                        num_text = thai_num[digit] + thai_unit[i] + num_text
            return num_text


if __name__ == "__main__":
    number = int(input())
    solution = Solution()
    print(solution.number_to_thai(number))