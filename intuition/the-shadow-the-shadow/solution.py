def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    magnitude = sum((v**2 for v in direction))**0.5
    direction = [v / magnitude for v in direction]
    return arrow[0] * direction[0] + arrow[1] * direction[1]
