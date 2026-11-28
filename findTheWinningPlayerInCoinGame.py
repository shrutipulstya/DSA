# 3222. Find the Winning Player in Coin Game (Easy)
# https://leetcode.com/problems/find-the-winning-player-in-coin-game/

# You are given two positive integers x and y, denoting the number of coins with values 75 and 10 respectively.
#
# Alice and Bob are playing a game. Each turn, starting with Alice, the player must pick up coins with a total value 115. If the player is unable to do so, they lose the game.
#
# Return the name of the player who wins the game if both players play optimally.
#
#
# Example 1:
#
# Input: x = 2, y = 7
#
# Output: "Alice"
#
# Explanation:
#
# The game ends in a single turn:
#
# 	- Alice picks 1 coin with a value of 75 and 4 coins with a value of 10.
#
# Example 2:
#
# Input: x = 4, y = 11
#
# Output: "Bob"
#
# Explanation:
#
# The game ends in 2 turns:
#
# 	- Alice picks 1 coin with a value of 75 and 4 coins with a value of 10.
# 	- Bob picks 1 coin with a value of 75 and 4 coins with a value of 10.
#
#
# Constraints:
#
# 	- 1 <= x, y <= 100


# only way to make 115 is 1 coin of 75 + 4 coins of 10
# (2 * 75 = 150 is too much, and 10s alone can never make 115)
# so every turn is forced, no real choice -> just simulate


# BRUTE FORCE APPROACH
# keep taking 1 x 75 and 4 x 10 each turn and switch players
# whoever can't pick on their turn loses
# TC: O(min(x, y)), SC: O(1)

def winningPlayerBrute(x, y):
    turn = "Alice"
    while x >= 1 and y >= 4:
        x -= 1
        y -= 4
        turn = "Bob" if turn == "Alice" else "Alice"
    # the player whose turn it is now can't move, so the other one wins
    return "Bob" if turn == "Alice" else "Alice"


# OPTIMAL APPROACH
# total turns possible = min(x, y // 4)
# alice plays turns 1, 3, 5... so if total turns is odd alice made the last move
# TC: O(1), SC: O(1)

def winningPlayer(x, y):
    turns = min(x, y // 4)
    return "Alice" if turns % 2 == 1 else "Bob"


print(winningPlayerBrute(2, 7))  # Alice
print(winningPlayerBrute(4, 11))  # Bob
print(winningPlayer(2, 7))  # Alice
print(winningPlayer(4, 11))  # Bob
