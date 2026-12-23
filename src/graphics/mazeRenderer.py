from mazegenerator import MazeGenerator
from mlx import Mlx
from .window import Window
import os


class MazeRenderer:
    def __init__(self, maze, window, cell_size):
        self.maze = maze
        self.window = window
        self.cell_size = cell_size
        self.maze_w = len(maze[0]) * cell_size
        self.maze_h = len(maze) * cell_size
        self.offset_x  = (window.width - self.maze_w) //  2
        self.offset_y = (window.height - self.maze_h) // 2
        self.mlx = window.m
        self.mlx_ptr = window.mlx_ptr
        self.win_ptr = window.win

maze = MazeGenerator()

print(maze.maze)
