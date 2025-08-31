import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

G = 4 * np.pi ** 2  # Gravitational constant
dt = 0.01

class CelestialBody:
    def __init__(self, name, mass, position, velocity, color, size):
        self.name = name
        self.mass = mass
        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)
        self.color = color
        self.size = size

def create_simulation():
    sun = CelestialBody("Sun", 1.0, [0, 0], [0, 0], 'gold', 175)
    earth = CelestialBody("Earth", 0.0, [1.0, 0], [0, 2 * np.pi], 'dodgerblue', 25)
    mars = CelestialBody("Mars", 0.0, [1.524, 0], [0, 2 * np.pi / np.sqrt(1.524)], 'orangered', 20)
    jupiter = CelestialBody("Jupiter", 0.0, [5.2, 0], [0, 2 * np.pi / np.sqrt(5.2)], 'darkorange', 45)
    bodies = [sun, earth, mars, jupiter]

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_aspect('equal')
    ax.set_facecolor('black')
    ax.grid(True, color='gray', linestyle='dotted')

    scat = ax.scatter(
        [body.position[0] for body in bodies],
        [body.position[1] for body in bodies],
        s=[body.size for body in bodies],
        c=[body.color for body in bodies],
        edgecolors='white'
    )

    def update(frame):
        for body in bodies[1:]:
            r_vec = sun.position - body.position
            r = np.linalg.norm(r_vec)
            a_old = G * sun.mass * r_vec / r**3

            body.velocity += a_old * dt / 2
            body.position += body.velocity * dt
            r_vec_new = sun.position - body.position
            r_new = np.linalg.norm(r_vec_new)
            a_new = G * sun.mass * r_vec_new / r_new**3
            body.velocity += a_new * dt / 2

        scat.set_offsets([body.position for body in bodies])
        return scat,

    ani = animation.FuncAnimation(fig, update, frames=500, interval=20, blit=True)
    ani.save('simulation.gif', writer='pillow', fps=30)
    plt.close(fig)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Running the simulation, please wait...")
    create_simulation()
    with open('simulation.gif', 'rb') as animation_file:
        await update.message.reply_animation(animation_file)

def main():
    # Replace YOUR_BOT_TOKEN with your Telegram bot token
    application = ApplicationBuilder().token("8418877363:AAHn9-k071ei87vxI4dpbhD8hOPcey_q6Ko").build()

    application.add_handler(CommandHandler("start", start))

    application.run_polling()

if __name__ == '__main__':
    main()
