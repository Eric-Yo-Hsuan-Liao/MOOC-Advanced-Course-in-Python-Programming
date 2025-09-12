

class ListHelper:
    
    @classmethod
    def greatest_frequency(cls, my_list: list):
        greatest = 0
        greatest_element = my_list[0]
        for i in my_list:
            if my_list.count(i) > greatest:
                greatest = my_list.count(i)
                greatest_element = i
        return greatest_element
## dictionary method
        # nums = {}
        # greatest = 0
        # for i in my_list:
        #     if i not in nums:
        #         nums[i] = 1
        #     else:
        #         nums[i] += 1
        # for key, value in nums.items():
        #     if value > greatest:
        #         greatest = value
        #         greatest_key = key
        # return greatest_key

    @classmethod
    def doubles(cls, my_list: list):
        nums = set(my_list)
        dupls = 0
        for i in nums:
            if my_list.count(i) >= 2:
                dupls += 1
        return dupls
## dictionary method
        # nums = {}
        # dupls = 0
        # for i in my_list:
        #     if i not in nums:
        #         nums[i] = 1
        #     else:
        #         nums[i] += 1
        # for key, value in nums.items():
        #     if value > 1:
        #         dupls += 1
        # return dupls

numbers = [1, 1, 2, 1, 3, 3, 4, 5, 5, 5, 6, 5, 5, 5]
print(ListHelper.greatest_frequency(numbers))
print(ListHelper.doubles(numbers))