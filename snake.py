import random, curses

# =============================
#        TETRIS GAME
# =============================
# Controls:
#  - W     : Move up
#  - S     : Move down
#  - A     : Move right
#  - D     : Move left
#  - R     : Restart game
#  - Q     : Quit (on Game Over screen)
# =============================

def play_game(w):
    sh, sw = w.getmaxyx()
    w.keypad(True)
    w.timeout(100)

    # Snake init
    snk_x = sw // 4
    snk_y = sh // 2
    snake = [
        [snk_y, snk_x],
        [snk_y, snk_x - 1],
        [snk_y, snk_x - 2]
    ]

    # First food
    food = [sh // 2, sw // 2]
    w.addch(food[0], food[1], curses.ACS_PI)

    direction = curses.KEY_RIGHT
    score = 0

    while True:
        w.clear()
        w.border()
        w.addstr(0, 2, f" Score: {score} ")

        # Draw food
        w.addch(food[0], food[1], curses.ACS_PI)

        # Draw snake
        for y, x in snake:
            w.addch(y, x, curses.ACS_BLOCK)

        key = w.getch()

        # WASD mapping
        if key in [ord('w'), ord('W')]:
            key = curses.KEY_UP
        elif key in [ord('s'), ord('S')]:
            key = curses.KEY_DOWN
        elif key in [ord('a'), ord('A')]:
            key = curses.KEY_LEFT
        elif key in [ord('d'), ord('D')]:
            key = curses.KEY_RIGHT

        # Update direction (no 180 turns)
        if key in [curses.KEY_RIGHT, curses.KEY_LEFT, curses.KEY_UP, curses.KEY_DOWN]:
            if (direction == curses.KEY_UP and key != curses.KEY_DOWN) or \
               (direction == curses.KEY_DOWN and key != curses.KEY_UP) or \
               (direction == curses.KEY_LEFT and key != curses.KEY_RIGHT) or \
               (direction == curses.KEY_RIGHT and key != curses.KEY_LEFT):
                direction = key

        # Move snake
        head = [snake[0][0], snake[0][1]]
        if direction == curses.KEY_DOWN:
            head[0] += 1
        elif direction == curses.KEY_UP:
            head[0] -= 1
        elif direction == curses.KEY_LEFT:
            head[1] -= 1
        elif direction == curses.KEY_RIGHT:
            head[1] += 1

        snake.insert(0, head)

        # Collision check
        if (
            head[0] in [0, sh-1] or
            head[1] in [0, sw-1] or
            head in snake[1:]
        ):
            msg1 = f" GAME OVER! Score: {score} "
            msg2 = " Press R to Restart or Q to Quit "
            w.addstr(sh // 2, sw // 2 - len(msg1)//2, msg1)
            w.addstr(sh // 2 + 1, sw // 2 - len(msg2)//2, msg2)
            w.refresh()

            while True:
                choice = w.getch()
                if choice in [ord('r'), ord('R')]:
                    return True   # restart
                elif choice in [ord('q'), ord('Q'), 27]:  # 27 = ESC
                    return False  # quit

        # Eating food
        if head == food:
            score += 1
            food = None
            while food is None:
                nf = [
                    random.randint(1, sh - 2),
                    random.randint(1, sw - 2)
                ]
                food = nf if nf not in snake else None
        else:
            tail = snake.pop()
            w.addch(tail[0], tail[1], ' ')

def main(stdscr):
    curses.curs_set(0)
    sh, sw = stdscr.getmaxyx()
    w = curses.newwin(sh, sw, 0, 0)

    while True:
        restart = play_game(w)
        if not restart:
            break  # exit game

if __name__ == "__main__":
    curses.wrapper(main)
