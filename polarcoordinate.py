import cmath

def polar_coord(z):
    r = abs(z)
    phase = cmath.phase(z)

    return r, phase

z = complex(input().strip())
r, theta = polar_coord(z)
print(r)
print(theta)