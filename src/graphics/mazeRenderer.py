from mazegenerator import MazeGenerator
from mlx import Mlx
from window import Window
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

    def draw_maze(self) -> None:
        for row_index, row  in enumerate(self.maze):
            for col_index, col in enumerate(row):
                cell: int = col
                self.draw_cell(row_index, col_index, cell)

    def draw_cell(self, row_index, col_index, cell) -> None:
        px_x = self.offset_x + col_index * self.cell_size
        px_y = self.offset_y + row_index * self.cell_size

        if (cell & 1) == 1:
            self.draw_wall(px_x, px_y, 1)
        if (cell & 2) == 2:
            self.draw_wall(px_x, px_y, 2)
        if (cell & 4) == 4:
            self.draw_wall(px_x, px_y, 4)
        if (cell & 8) == 8:
            self.draw_wall(px_x, px_y, 8)

maze = MazeGenerator()

print(maze.maze)
print(10 & 1)
print(10 & 2)
print(10 & 4)
print(10 & 8)
