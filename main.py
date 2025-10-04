from random import choice

ascii = ["""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""", """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""", """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""]

def get_choice(value: str) -> int:
    convert = int(value)
    if convert not in range(3):
        raise ValueError
    return convert

while True:
    try:
        your_move = get_choice(input("Type 0 for rock, 1 for paper and 2 for scissors: >> "))
        ai_move = choice(range(2))

        print(ascii[your_move])
        print("Computer chose:")
        print(ascii[ai_move])

        if your_move == ai_move:
            print("It's a tie.")
        elif your_move == 2 and ai_move == 1:
            print("You win!")
        elif your_move == 1 and ai_move == 0:
            print("You win!")
        elif your_move == 0 and ai_move == 2:
            print("You win!")
        else:
            print("Computer wins!")

    except ValueError:
        print("(Please type valid integer between 0 and 2.)")
