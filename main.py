import turtle
import pandas

screen = turtle.Screen()
screen.title("US States Game")
image = 'blank_states_img.gif'
screen.addshape(image)

turtle.shape(image)

game_on = True
data = pandas.read_csv('50_states.csv')
states = data['state']
correct_guesses = []
while len(correct_guesses) < 50:
    answer = screen.textinput(title=f'{len(correct_guesses)}/50 States Correct', prompt="What's another state's name?")
    answer_title = answer.title()
    for state in states:
        if state == answer_title:
            row = data[states == state]
            xcor = int(row['x'])
            ycor = int(row['y'])
            text_turtle = turtle.Turtle()
            text_turtle.hideturtle()  # Hide the turtle icon so only the text is visible
            text_turtle.penup()
            text_turtle.goto(xcor, ycor)  # Position the turtle where you want the text
            text_turtle.write(answer_title, align="center", font=("Arial", 10, "normal"))  # Write text on the screen
            correct_guesses.append(answer_title)
    if answer_title == 'Exit':
        break

list_states = data['state'].to_list()
remaining_states = [state for state in list_states if state not in correct_guesses]
# remaining_states = []
# print(list_states)
# for state in list_states:
#     if state not in correct_guesses:
#         remaining_states.append(state)

new_data = pandas.DataFrame(remaining_states)
new_data.to_csv("states_to_learn.csv")

screen.exitonclick()