from collections import Counter


def main():
    with open("input.txt", "r") as f:
        nums = [int(x) for x in f.read().split()]

    top3 = Counter(nums).most_common(3)

    for num, count in top3:
        print(f"{num}: {count}")
        
    print(Counter(nums).most_common()[:-4:-1])


main()