from mazegenerator import MazeGenerator
from mlx import Mlx
import os


class Renderer:
    def __init__(self, width: int, height: int):
        self.m = Mlx()
        self.mlx_ptr = self.m.mlx_init()
        self.width = width
        self.height = height
        self.win = self.m.mlx_new_window(
            self.mlx_ptr,
            self.width,
            self.height,
            "pacman window")

    def start_loop(self):
        self.m.mlx_loop(self.mlx_ptr)

    def _on_key(self, key, param):
        if key == 65307:
            os._exit(0)

    def close_window(self):
        self.m.mlx_key_hook(self.win, self._on_key, None)
        self.m.mlx_hook(self.win, 33, 0, lambda p: os._exit(0), None)


rr = Renderer(1000, 800)
rr.close_window()
rr.m.mlx_string_put(rr.mlx_ptr, rr.win, 0, 0, 0xFFFFFFFF, "hello world")
img_ptr = rr.m.mlx_new_image(rr.mlx_ptr, 200, 200)

data, bpp, size_line, fmt = rr.m.mlx_get_data_addr(img_ptr)

for offset in range(0, size_line * 50, 4):
    data[offset:offset + 4] = bytes([0x00, 0x00, 0xFF, 0xFF])

rr.m.mlx_put_image_to_window(rr.mlx_ptr, rr.win, img_ptr, 0, 0)

rr.start_loop()
rr.m.mlx_release(rr.mlx_ptr)
