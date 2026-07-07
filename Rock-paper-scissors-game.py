rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)2
'''
game_images=[rock, paper, scissors]
Choice=int(input('what do you choose? Type "0" for rock, "1" for paper or "2" for scissors:\n '))
print(game_images[Choice])
import random
computer_choice=random.randint(0,2)
print("computer chose:")
print(game_images[computer_choice])
print(f"computer choice{computer_choice}")

if Choice >=3 or Choice<0:
    print("you typed an invalid number")
elif computer_choice==0 and Choice==2:
    print("you loose!")
elif Choice==0 and computer_choice==2:
    print("you win!")
elif computer_choice > Choice:
    print("you loose!")
elif Choice> computer_choice:
    print("you win!")
elif computer_choice==Choice:
    print("it's a draw")

