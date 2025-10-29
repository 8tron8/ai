def vacuum_world():
    world_state = {'A': '', 'B': ''}
    cost = 0

    location_input = input("Enter Location of Vacuum (A or B): ").upper()
    
    if location_input not in ('A', 'B'):
        print("Invalid location. Please enter 'A' or 'B'.")
        return

    status_input = input(f"Enter status of {location_input} (1=Dirty, 0=Clean): ")
    
    if location_input == 'A':
        other_location = 'B'
    else:
        other_location = 'A'
        
    status_input_complement = input(f"Enter status of {other_location} (1=Dirty, 0=Clean): ")

    world_state[location_input] = status_input
    world_state[other_location] = status_input_complement

    print(f"Initial World State: {world_state}")


    if location_input == 'A':
        print("Vacuum is placed in Location A")
        if status_input == '1':
            print("Location A is Dirty.")
            world_state['A'] = '0'
            cost += 1 
            print(f"Location A has been Cleaned. (Cost: {cost})")
            
            if status_input_complement == '1':
                print("Location B is Dirty.")
                print("Moving right to Location B.")
                cost += 1 
                print(f"Moved to B. (Cost: {cost})")
                
                world_state['B'] = '0'
                cost += 1 
                print(f"Location B has been Cleaned. (Cost: {cost})")
            else:
                print("Location B is already clean.")

        elif status_input == '0':
            print("Location A is already clean.")
            if status_input_complement == '1':
                print("Location B is Dirty.")
                print("Moving RIGHT to Location B.")
                cost += 1 
                print(f"Moved to B. (Cost: {cost})")
                
               
                world_state['B'] = '0'
                cost += 1 
                print(f"Location B has been Cleaned. (Cost: {cost})")
            else:
                print("Location B is already clean.")
        
    else: 
        print("Vacuum is placed in Location B")
        if status_input == '1':
            print("Location B is Dirty.")
            world_state['B'] = '0'
            cost += 1 
            print(f"Location B has been Cleaned. (Cost: {cost})")
            
            if status_input_complement == '1':
                print("Location A is Dirty.")
                print("Moving LEFT to Location A.")
                cost += 1 
                print(f"Moved to A. (Cost: {cost})")
                
                world_state['A'] = '0'
                cost += 1 
                print(f"Location A has been Cleaned. (Cost: {cost})")
            else:
                print("Location A is already clean.")

        elif status_input == '0':
            print("Location B is already clean.")
            if status_input_complement == '1':
                print("Location A is Dirty.")
                print("Moving LEFT to Location A.")
                cost += 1
                print(f"Moved to A. (Cost: {cost})")
                
          
                world_state['A'] = '0'
                cost += 1 
                print(f"Location A has been Cleaned. (Cost: {cost})")
            else:
                print("Location A is already clean.")

    print(f"FINAL (CLEANED) STATE: {world_state}")
    print(f"Total Performance Measurement (Cost): {str(cost)}")

vacuum_world()
