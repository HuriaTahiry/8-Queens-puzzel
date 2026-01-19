import random
import math
import sys

class EightQueens:
    def __init__(self, state=None):
        if state is None:
            self.state = [random.randint(1,8) for _ in range(8)]
        else:
            self.state = state.copy()
        self.huri = self.calc_huri()

    def calc_huri(self):
        c = 0
        for i in range(8):
            for j in range(i+1,8):
                if self.state[i] == self.state[j]:
                    c += 1
                if abs(self.state[i]-self.state[j]) == abs(i-j):
                    c += 1
        return c

    def get_succ(self):
        succ = []
        for col in range(8):
            cur_row = self.state[col]
            for new_row in range(1,9):
                if new_row != cur_row:
                    new_state = self.state.copy()
                    new_state[col] = new_row
                    succ.append(EightQueens(new_state))
        return succ

    def __str__(self):
        b = ""
        for row in range(8,0,-1):
            line = ""
            for col in range(8):
                if self.state[col] == row:
                    line += "Q "
                else:
                    line += "- "
            b += line.strip() + "\n"
        return b

    def show(self):
        board = [["-" for _ in range(8)] for _ in range(8)]
        for col,row in enumerate(self.state):
            board[8-row][col] = "Q"
        r = ""
        for i in range(8):
            r += " ".join(board[i]) + "\n"
        return r


def random_restart_hc(init, max_r=1000, see=False):
    cur = init
    cost = 0
    restart = 0
    if see:
        print("Random Restart Hill")
        print("Init board with", cur.huri, "problems:")
        print(cur.show())

    while restart < max_r:
        steps = 0
        while True:
            succ = cur.get_succ()
            cost += len(succ)
            best = min(succ, key=lambda x: x.huri)
            if best.huri >= cur.huri:
                break
            cur = best
            steps += 1
            if cur.huri == 0:
                if see:
                    print("solved in", steps, "steps and", restart, "restarts")
                    print(cur.show())
                return cur, cost, restart, True
        cur = EightQueens()
        restart += 1
        if see and restart % 100 == 0:
            print("Restart", restart, "best so far", cur.huri)
    if see:
        print("No sol after", max_r, "restarts")
        print("Best had", cur.huri, "conflicts")
    return cur, cost, restart, False


def sim_an(init, max_it=10000, see=False):
    cur = init
    cost = 0
    temp = 1.0
    cool = 0.95
    steps = 0
    if see:
        print("Sim an")
        print("Init board with", cur.huri, "conflicts:")
        print(cur.show())

    for i in range(max_it):
        if cur.huri == 0:
            if see:
                print("solved in", steps, "steps")
                print(cur.show())
            return cur, cost, 0, True

        succ = cur.get_succ()
        cost += len(succ)
        nxt = random.choice(succ)
        d = cur.huri - nxt.huri
        if d > 0:
            cur = nxt
        else:
            p = math.exp(d / temp)
            if random.random() < p:
                cur = nxt
        temp *= cool
        steps += 1
        if see and steps % 1000 == 0:
            print("step", steps, "temp", round(temp,4), "conf", cur.huri)
    if see:
        print("No sol after", max_it, "iters")
        print("Best had", cur.huri, "conflicts")
    return cur, cost, 0, cur.huri == 0


def run_test(n, max_r=1000):
    print("Runing test on", n, "boards\n")
    hc_cost, hc_re, hc_sol = [], [], 0
    sa_cost, sa_re, sa_sol = [], [], 0

    for i in range(n):
        init = EightQueens()
        hc_s, hc_c, hc_r, hc_ok = random_restart_hc(init, max_r)
        hc_cost.append(hc_c)
        hc_re.append(hc_r)
        if hc_ok: hc_sol += 1

        sa_s, sa_c, sa_r, sa_ok = sim_an(init)
        sa_cost.append(sa_c)
        sa_re.append(sa_r)
        if sa_ok: sa_sol += 1

        if (i+1) % 50 == 0:
            print("Done", i+1, "boards")

    print("="*60)
    print("RESULTS")
    print("="*60)
    print("Total:", n)
    print("Hill Climb:")
    print(" avg cost:", sum(hc_cost)/len(hc_cost))
    print(" avg restart:", sum(hc_re)/len(hc_re))
    print(" success:", hc_sol, "/", n)
    print("Sim Anneal:")
    print(" avg cost:", sum(sa_cost)/len(sa_cost))
    print(" avg restart:", sum(sa_re)/len(sa_re))
    print(" success:", sa_sol, "/", n)


def main():
    print("8 Queens puzzle solver\n")
    try:
        n = int(input("how many boards? "))
        if n == 1:
            see = input("show steps? (y/n): ").lower().startswith('y')
            init = EightQueens()
            print("="*40)
            random_restart_hc(init, see=see)
            print("="*40)
            sim_an(init, see=see)
        else:
            max_r = int(input("max restarts (min 1000): ") or 1000)
            run_test(n, max_r)
    except:
        print("error or wrong input")

if __name__ == "__main__":
    main()
