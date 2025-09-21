import turtle
import pandas 

def main():
    # Set up the screen
    screen = turtle.Screen()
    screen.title("US States Game")
    screen.addshape("blank_states_img.gif")
    turtle.shape("blank_states_img.gif")
    # Read the states data
    states_data = pandas.read_csv("50_states.csv")
    states_list = states_data.state.to_list()
    # Keep track of guessed states and score
    guessed_states = []
    score = 0
    
    # Create turtle for writing state names
    state_writer = turtle.Turtle()
    state_writer.hideturtle()
    state_writer.penup()
    
    # Game loop
    while len(guessed_states) < 50:
        # Get user input
        answer_state = screen.textinput(
            title=f"{score}/50 States Correct", 
            prompt="What's another state's name?"
        ).title()
        
        # Check if user wants to exit
        if answer_state == "Exit":
            break
      
          
        # Check if state is correct and not already guessed
        if answer_state in states_list and answer_state not in guessed_states:
            # Add to guessed states
            guessed_states.append(answer_state)
            score += 1
            # Get coordinates for the state
            state_info = states_data[states_data.state == answer_state]
            x = int(state_info.x)
            y = int(state_info.y)
            
            # Write state name on the map
            state_writer.goto(x, y)
            state_writer.write(answer_state, align="center", font=("Arial", 8, "normal"))
       
        if answer_state in guessed_states:
            state_writer.write(answer_state, align="center", font=("Arial", 8, "normal"))

        

    
    # Game completion message
    if score == 50:
        state_writer.goto(0, 0)
        state_writer.write("Congratulations! You've named all 50 states!", 
                          align="center", font=("Arial", 16, "bold"))
    else:
        # Show states that were missed
        missing_states = [state for state in states_list if state not in guessed_states]
        missing_df = pandas.DataFrame(missing_states)
        missing_df.to_csv("states_to_learn.csv")
        
        state_writer.goto(0, 0)
        state_writer.write(f"Game Over! You got {score}/50 states correct.\nMissing states saved to 'states_to_learn.csv'", 
                          align="center", font=("Arial", 14, "bold"))
    
    # Keep window open
    screen.exitonclick()

if __name__ == "__main__":
    main()