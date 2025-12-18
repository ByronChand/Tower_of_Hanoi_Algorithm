def hanoi_solver(n):
    # Create the first rod (rod_a) and place all disks on it.
    # range(n, 0, -1) generates numbers from n down to 1.
    # Example when n = 3 → [3, 2, 1]
    # The smallest disk (1) is at the end of the list, representing the top.
    rod_a = list(range(n, 0, -1))

    # Create the second rod (rod_b), which starts empty.
    rod_b = []

    # Create the third rod (rod_c), which also starts empty.
    rod_c = []

    # This list will store every state of the puzzle as a string.
    # Each entry represents one move (or the starting state).
    moves = []

    def record_state():
        # Convert the current state of all three rods into a string.
        # The rods are separated by spaces to match the required output format.
        # Example: "[3, 2] [] [1]"
        moves.append(f"{rod_a} {rod_b} {rod_c}")

    def move_disks(num, source, target, auxiliary):
        # This function recursively moves 'num' disks
        # from the source rod to the target rod
        # using the auxiliary rod as a helper.

        # Base case: if there is only one disk to move
        if num == 1:
            # Remove the top disk from the source rod using pop()
            # and place it on top of the target rod using append().
            target.append(source.pop())

            # Record the state of the rods after this move.
            record_state()

        # Recursive case: more than one disk needs to be moved
        else:
            # Step 1:
            # Move the top (num - 1) disks from the source rod
            # to the auxiliary rod, using the target rod as a helper.
            move_disks(num - 1, source, auxiliary, target)

            # Step 2:
            # Move the remaining largest disk from the source rod
            # directly to the target rod.
            target.append(source.pop())

            # Record the state of the rods after moving the largest disk.
            record_state()

            # Step 3:
            # Move the (num - 1) disks from the auxiliary rod
            # onto the target rod, using the source rod as a helper.
            move_disks(num - 1, auxiliary, target, source)

    # Record the initial starting arrangement of the puzzle
    # before any moves are made.
    record_state()

    # Start solving the puzzle by moving all n disks
    # from rod_a (starting rod)
    # to rod_c (destination rod)
    # using rod_b as the auxiliary rod.
    move_disks(n, rod_a, rod_c, rod_b)

    # Join all recorded states into a single string,
    # with each move on its own line, and return it.
    return "\n".join(moves)
