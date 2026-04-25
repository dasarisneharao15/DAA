#Write a Python program to solve the Fake Coin Problem using a divide-and-conquer approach.
def fake_coin(coins, left, right):
    if left == right:
        return left

    mid = (left + right) // 2

    if sum(coins[left:mid+1]) < sum(coins[mid+1:right+1]):
        return fake_coin(coins, left, mid)
    else:
        return fake_coin(coins, mid+1, right)


coins = [10,10,10,9,10,10,10]   # 9 is fake coin
index = fake_coin(coins,0,len(coins)-1)

print("Fake coin found at index:", index)