# writinglistsstrings.py
# Ben Underwood

def avg(numbers):
    """Return the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def mangle(s):
    """Return the mangled version of the string s."""
    s = s.upper()
    s = s[:2] + s[3:]
    s = s[:-3] + s[-2:]
    return s

def count_e(strings):
    """Return the number of times 'E' or 'e' appears in the list 'strings'."""
    num_es = sum(s.count("e") + s.count("E") for s in strings)
    return num_es

def count_vowels(strings):
    """Return the number of vowels in the list 'strings'."""
    vowels = "aeiouAEIOU"
    num_vowels = sum(sum(1 for char in s if char in vowels) for s in strings)
    return num_vowels

def main():
    # Part 1: Average of 20 numbers
    numbers = []
    for i in range(20):
        num = float(input(f"Enter number {i+1}: "))
        numbers.append(num)
    print(f"The average is: {avg(numbers)}")

    # Part 2: Mangle a string
    user_string = input("Enter a string to mangle: ")
    mangled_string = mangle(user_string)
    print(f"Mangled string: {mangled_string}")

    # Part 3: Count 'E's in a list of strings
    strings = []
    for i in range(5):
        s = input(f"Enter string {i+1}: ")
        strings.append(s)
    total_es = count_e(strings)
    print(f"Total number of 'E's and 'e's: {total_es}")

    # Part 4: Count vowels in a list of strings
    total_vowels = count_vowels(strings)
    print(f"Total number of vowels: {total_vowels}")


if __name__ == "__main__":
    main()