import sys
import os

print("Is TTY:", sys.stdin.isatty())
print("Platform:", sys.platform)
print("Python:", sys.version)
print("Executable:", sys.executable)
print("IDLE:", 'idlelib' in sys.modules)
print("Jupyter:", 'ipykernel' in sys.modules)

def solver(topass, shapes, dims) :
    topleft = len(shapes)
    curshape = shapes[0]

    relevdims = dims[0]

    for i in range(4) :
        if i >= relevdims[0] :
            continue
        for j in range(4) :
            if j >= relevdims[1] :
                continue
            sumxmove = 0
            sumymove = 0
            cpyoftopass = [row[:] for row in topass]
            for move in curshape :
                if move == (-1, -1) :
                    break
                sumxmove += move[0]
                sumymove += move[1]
                topass[i+sumxmove][j+sumymove]
            sofar, didit = solver(topass, shapes[1:], dims[1:])
            if didit :
                sofar.append((i, j))
                return sofar, True
            topass = cpyoftopass

    return [], False


def main() :
    raw = input("test: ")
    print(f"Got: '{raw}', length: {len(raw)}")
    topass = [[], [], [], []]
    for i in range(4) :
        for j in range(4) :
            sys.stdout.flush()
            tp = int(input(f"boardval at {i}{j}"))
            topass[i].append(tp)
    shapes = [[], [], [], [], [], []] #make this the FLATTENED index
    dims = [[], [], [], [], [], []]

    for i in range(6) :
        sys.stdout.flush()
        tp = int(input("xwidth (avail):"))
        sys.stdout.flush()
        t2 = int(input("ywidth (avail):"))
        dims[i].append(tp)
        dims[i].append(t2)
        for j in range(4) :
            sys.stdout.flush()
            tp = int(input("relexpos:"))
            sys.stdout.flush()
            t2 = int(input("releypos:"))
            shapes[i].append((tp, t2))
    solve, st = solver(topass, shapes, dims)
    print(solve)
    return
if __name__ == "__main__":
        main()
