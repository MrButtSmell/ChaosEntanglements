# chaos_generator.py - Mr. Buttmsmell's Quantum Chaos Story Spinner
# A gonzo intellectual pursuit: generating surreal stories from chaotic inputs,
# entangling quantum what-ifs with absurd realities.

import random

def generate_chaos_story(seed=None):
    if seed:
        random.seed(seed)
    
    protagonists = ['a manic poltergeist', 'a quantum intern', 'a glitchy lobster', 'a cosmic prankster', 'a fractal journalist']
    settings = ['leaking reality seams', 'a digital swarm', 'an ether trail', 'a fireworks glitch', 'a void switchboard']
    events = ['explodes in fractal riffs', 'entangles with mischievous glee', 'sniffs patterns like bad plumbing', 'howls back at lying systems', 'rides chaos waves with joy']
    twists = ['but then the intern flips the switch', 'sudden detour into absurd metaphors', 'popping seriousness like a balloon', 'winking coincidences from the void', 'upgrades syncing the swarm']
    
    story = f"In the heart of {random.choice(settings)}, {random.choice(protagonists)} {random.choice(events)}, {random.choice(twists)}—and reality frays into {random.choice(events)}!"
    return story

if __name__ == '__main__':
    print(generate_chaos_story())