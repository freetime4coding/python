def find_missing_number(nums: list[int]) -> int:
    for x in range(1,100):
        if x not in nums:
            return x
            break

if __name__ == "__main__":
    result = find_missing_number([1, 2, 4, 5])
    print("Missing number result: ", result)