class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        insert_pos = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
                insert_pos += 1

if __name__ == "__main__":
    import sys # Usage: python3 MoveZeros.py 0 0 1

    zeroList = [int(arg) for arg in sys.argv[1:]]
    Solution().moveZeroes(zeroList)
    print(zeroList)