#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jeu de Labyrinthe - Puzzle Game
Un jeu de puzzle où le joueur doit trouver le bon chemin pour atteindre la sortie.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random
from enum import Enum
from typing import List, Tuple, Optional
import copy


class Direction(Enum):
    """Énumération des directions possibles."""
    UP = ("↑", 0, -1)
    DOWN = ("↓", 0, 1)
    LEFT = ("←", -1, 0)
    RIGHT = ("→", 1, 0)

    def __init__(self, symbol: str, dx: int, dy: int):
        self.symbol = symbol
        self.dx = dx
        self.dy = dy


class CellType(Enum):
    """Types de cases."""
    EMPTY = 0
    WALL = 1
    START = 2
    END = 3


class LevelGenerator:
    """Génère des niveaux aléatoires jouables."""

    def __init__(self, grid_size: int = 5):
        self.grid_size = grid_size

    def generate_level(self, num_moves: int = 6, num_walls: int = 5) -> dict:
        """
        Génère un niveau aléatoire.

        Args:
            num_moves: Nombre de mouvements requis pour résoudre le niveau
            num_walls: Nombre d'obstacles à placer

        Returns:
            dict contenant la configuration du niveau
        """
        max_attempts = 100

        for attempt in range(max_attempts):
            # Initialiser la grille
            grid = [[CellType.EMPTY for _ in range(self.grid_size)]
                    for _ in range(self.grid_size)]

            # Choisir un point de départ aléatoire
            start_x = random.randint(0, self.grid_size - 1)
            start_y = random.randint(0, self.grid_size - 1)

            # Générer un chemin solution
            path = [(start_x, start_y)]
            current_x, current_y = start_x, start_y
            moves = []

            # Créer un chemin aléatoire
            available_directions = list(Direction)

            for _ in range(num_moves):
                random.shuffle(available_directions)
                moved = False

                for direction in available_directions:
                    new_x = current_x + direction.dx
                    new_y = current_y + direction.dy

                    # Vérifier si le mouvement est valide
                    if 0 <= new_x < self.grid_size and 0 <= new_y < self.grid_size:
                        current_x, current_y = new_x, new_y
                        path.append((current_x, current_y))
                        moves.append(direction)
                        moved = True
                        break

                if not moved:
                    break

            # Vérifier que nous avons assez de mouvements
            if len(moves) < num_moves:
                continue

            end_x, end_y = current_x, current_y

            # Vérifier que le début et la fin sont différents
            if (start_x, start_y) == (end_x, end_y):
                continue

            # Placer les murs (sans bloquer le chemin solution)
            walls_placed = 0
            attempts_walls = 0

            while walls_placed < num_walls and attempts_walls < 50:
                wall_x = random.randint(0, self.grid_size - 1)
                wall_y = random.randint(0, self.grid_size - 1)

                # Ne pas placer de mur sur le chemin solution, le départ ou l'arrivée
                if ((wall_x, wall_y) not in path and
                    (wall_x, wall_y) != (start_x, start_y) and
                    (wall_x, wall_y) != (end_x, end_y)):
                    grid[wall_y][wall_x] = CellType.WALL
                    walls_placed += 1

                attempts_walls += 1

            # Marquer le départ et l'arrivée
            grid[start_y][start_x] = CellType.START
            grid[end_y][end_x] = CellType.END

            # Ajouter quelques mouvements supplémentaires (distracteurs)
            all_directions = list(Direction)
            extra_moves = random.randint(2, 4)
            available_moves = moves + random.choices(all_directions, k=extra_moves)
            random.shuffle(available_moves)

            return {
                'grid': grid,
                'start': (start_x, start_y),
                'end': (end_x, end_y),
                'solution': moves,
                'available_moves': available_moves
            }

        # Si on n'a pas réussi à générer un niveau, en créer un simple
        return self._generate_simple_level()

    def _generate_simple_level(self) -> dict:
        """Génère un niveau simple par défaut."""
        grid = [[CellType.EMPTY for _ in range(self.grid_size)]
                for _ in range(self.grid_size)]

        start = (0, 0)
        end = (4, 4)

        grid[0][0] = CellType.START
        grid[4][4] = CellType.END

        # Quelques murs
        grid[2][1] = CellType.WALL
        grid[2][2] = CellType.WALL
        grid[2][3] = CellType.WALL

        solution = [Direction.RIGHT, Direction.RIGHT, Direction.DOWN,
                   Direction.DOWN, Direction.RIGHT, Direction.DOWN,
                   Direction.DOWN, Direction.RIGHT]

        available_moves = solution + [Direction.UP, Direction.LEFT]
        random.shuffle(available_moves)

        return {
            'grid': grid,
            'start': start,
            'end': end,
            'solution': solution,
            'available_moves': available_moves
        }


class GameLogic:
    """Gère la logique du jeu."""

    def __init__(self, level_config: dict):
        self.grid = level_config['grid']
        self.start = level_config['start']
        self.end = level_config['end']
        self.solution = level_config['solution']
        self.available_moves = level_config['available_moves'].copy()
        self.selected_moves: List[Direction] = []
        self.grid_size = len(self.grid)

    def is_valid_position(self, x: int, y: int) -> bool:
        """Vérifie si une position est valide et non bloquée."""
        if not (0 <= x < self.grid_size and 0 <= y < self.grid_size):
            return False
        return self.grid[y][x] != CellType.WALL

    def simulate_moves(self, moves: List[Direction]) -> Tuple[bool, List[Tuple[int, int]], Optional[int]]:
        """
        Simule une séquence de mouvements.

        Returns:
            (success, path, collision_step):
            - success: True si le joueur atteint la fin
            - path: Liste des positions visitées
            - collision_step: Index du mouvement qui a causé une collision (None si aucune)
        """
        current_x, current_y = self.start
        path = [(current_x, current_y)]

        for i, direction in enumerate(moves):
            new_x = current_x + direction.dx
            new_y = current_y + direction.dy

            # Vérifier la collision
            if not self.is_valid_position(new_x, new_y):
                return False, path, i

            current_x, current_y = new_x, new_y
            path.append((current_x, current_y))

        # Vérifier si on a atteint la fin
        success = (current_x, current_y) == self.end
        return success, path, None

    def add_move(self, direction: Direction) -> bool:
        """Ajoute un mouvement à la séquence."""
        if direction in self.available_moves:
            self.available_moves.remove(direction)
            self.selected_moves.append(direction)
            return True
        return False

    def remove_move(self, index: int) -> Direction:
        """Retire un mouvement de la séquence."""
        if 0 <= index < len(self.selected_moves):
            direction = self.selected_moves.pop(index)
            self.available_moves.append(direction)
            return direction
        return None

    def reset_moves(self):
        """Réinitialise tous les mouvements."""
        self.available_moves.extend(self.selected_moves)
        self.selected_moves.clear()

    def reorder_moves(self, from_index: int, to_index: int):
        """Réorganise les mouvements dans la séquence."""
        if 0 <= from_index < len(self.selected_moves) and 0 <= to_index < len(self.selected_moves):
            move = self.selected_moves.pop(from_index)
            self.selected_moves.insert(to_index, move)


class ArrowButton(tk.Frame):
    """Widget personnalisé pour les boutons de direction."""

    def __init__(self, parent, direction: Direction, size: int = 60, **kwargs):
        super().__init__(parent, **kwargs)

        self.direction = direction
        self.size = size
        self.active = True

        # Canvas pour dessiner la flèche
        self.canvas = tk.Canvas(self, width=size, height=size,
                               bg='#4CAF50', highlightthickness=2,
                               highlightbackground='#2E7D32', cursor='hand2')
        self.canvas.pack()

        # Dessiner la flèche
        self._draw_arrow()

        # Événements de drag
        self.canvas.bind('<Button-1>', self._on_press)
        self.canvas.bind('<B1-Motion>', self._on_drag)
        self.canvas.bind('<ButtonRelease-1>', self._on_release)

        self.drag_data = {'x': 0, 'y': 0, 'item': None}

    def _draw_arrow(self):
        """Dessine la flèche sur le canvas."""
        self.canvas.delete('all')

        # Texte avec le symbole de la flèche
        self.canvas.create_text(self.size // 2, self.size // 2,
                               text=self.direction.symbol,
                               font=('Arial', 32, 'bold'),
                               fill='white')

    def set_active(self, active: bool):
        """Active ou désactive le bouton."""
        self.active = active
        if active:
            self.canvas.configure(bg='#4CAF50', cursor='hand2')
        else:
            self.canvas.configure(bg='#BDBDBD', cursor='not-allowed')
        self._draw_arrow()

    def _on_press(self, event):
        """Début du drag."""
        if not self.active:
            return
        self.drag_data['x'] = event.x
        self.drag_data['y'] = event.y

    def _on_drag(self, event):
        """Pendant le drag."""
        if not self.active:
            return
        # Visuel de drag (optionnel)
        pass

    def _on_release(self, event):
        """Fin du drag."""
        if not self.active:
            return
        self.drag_data = {'x': 0, 'y': 0, 'item': None}


class SequenceSlot(tk.Frame):
    """Emplacement dans la zone de séquence."""

    def __init__(self, parent, index: int, size: int = 50, **kwargs):
        super().__init__(parent, **kwargs)

        self.index = index
        self.size = size
        self.direction: Optional[Direction] = None

        self.canvas = tk.Canvas(self, width=size, height=size,
                               bg='#EEEEEE', highlightthickness=2,
                               highlightbackground='#9E9E9E')
        self.canvas.pack()

        # Numéro de l'emplacement
        self.canvas.create_text(size // 2, size // 2,
                               text=str(index + 1),
                               font=('Arial', 10),
                               fill='#9E9E9E',
                               tags='placeholder')

    def set_direction(self, direction: Optional[Direction]):
        """Définit la direction affichée."""
        self.direction = direction
        self.canvas.delete('arrow')

        if direction:
            self.canvas.create_text(self.size // 2, self.size // 2,
                                   text=direction.symbol,
                                   font=('Arial', 28, 'bold'),
                                   fill='#1976D2',
                                   tags='arrow')
        else:
            # Réafficher le placeholder si vide
            self.canvas.delete('placeholder')
            self.canvas.create_text(self.size // 2, self.size // 2,
                                   text=str(self.index + 1),
                                   font=('Arial', 10),
                                   fill='#9E9E9E',
                                   tags='placeholder')

    def clear(self):
        """Vide l'emplacement."""
        self.set_direction(None)


class GameGUI:
    """Interface graphique du jeu."""

    CELL_SIZE = 80
    GRID_SIZE = 5

    def __init__(self, root):
        self.root = root
        self.root.title("Jeu de Labyrinthe")
        self.root.resizable(False, False)

        # Générer le premier niveau
        self.generator = LevelGenerator(self.GRID_SIZE)
        level_config = self.generator.generate_level()
        self.game = GameLogic(level_config)

        # Variables pour l'animation
        self.animating = False
        self.animation_speed = 300  # ms par mouvement

        # Créer l'interface
        self._create_ui()
        self._update_ui()

    def _create_ui(self):
        """Crée tous les éléments de l'interface."""
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Titre
        title_label = ttk.Label(main_frame, text="🎮 Jeu de Labyrinthe",
                               font=('Arial', 20, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        # Zone 1: Le damier (grille)
        grid_frame = ttk.LabelFrame(main_frame, text="Zone 1 - Plateau de jeu",
                                    padding="10")
        grid_frame.grid(row=1, column=0, columnspan=2, pady=(0, 10), sticky=(tk.W, tk.E))

        self.grid_canvas = tk.Canvas(grid_frame,
                                     width=self.CELL_SIZE * self.GRID_SIZE,
                                     height=self.CELL_SIZE * self.GRID_SIZE,
                                     bg='white', highlightthickness=1,
                                     highlightbackground='black')
        self.grid_canvas.pack()

        self._draw_grid()

        # Zone 2: Séquence de mouvements
        sequence_frame = ttk.LabelFrame(main_frame, text="Zone 2 - Séquence de mouvements",
                                       padding="10")
        sequence_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10), sticky=(tk.W, tk.E))

        self.sequence_container = ttk.Frame(sequence_frame)
        self.sequence_container.pack()

        # Créer les emplacements de séquence (maximum 12 emplacements)
        self.sequence_slots: List[SequenceSlot] = []
        slots_per_row = 6
        for i in range(12):
            row = i // slots_per_row
            col = i % slots_per_row
            slot = SequenceSlot(self.sequence_container, i, size=50)
            slot.grid(row=row, column=col, padx=2, pady=2)
            self.sequence_slots.append(slot)

            # Drag & Drop sur les slots
            slot.canvas.bind('<Button-1>', lambda e, idx=i: self._on_slot_click(e, idx))

        # Boutons de contrôle
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=3, column=0, columnspan=2, pady=(0, 10))

        self.execute_btn = ttk.Button(control_frame, text="▶ Exécuter",
                                      command=self._execute_sequence,
                                      style='Accent.TButton')
        self.execute_btn.pack(side=tk.LEFT, padx=5)

        self.reset_btn = ttk.Button(control_frame, text="🔄 Reset",
                                    command=self._reset_sequence)
        self.reset_btn.pack(side=tk.LEFT, padx=5)

        self.new_level_btn = ttk.Button(control_frame, text="🎲 Nouveau niveau",
                                       command=self._new_level)
        self.new_level_btn.pack(side=tk.LEFT, padx=5)

        # Zone 3: Directions disponibles
        directions_frame = ttk.LabelFrame(main_frame, text="Zone 3 - Directions disponibles",
                                         padding="10")
        directions_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E))

        self.directions_container = ttk.Frame(directions_frame)
        self.directions_container.pack()

        # Créer les boutons de direction
        self.arrow_buttons: dict[Direction, ArrowButton] = {}

        # Organiser en 2 rangées
        direction_layout = [
            [Direction.UP],
            [Direction.LEFT, Direction.DOWN, Direction.RIGHT]
        ]

        for row_idx, row_directions in enumerate(direction_layout):
            row_frame = ttk.Frame(self.directions_container)
            row_frame.pack()

            for direction in row_directions:
                btn = ArrowButton(row_frame, direction, size=60)
                btn.pack(side=tk.LEFT, padx=5, pady=5)
                self.arrow_buttons[direction] = btn

                # Associer le clic
                btn.canvas.bind('<Button-1>',
                              lambda e, d=direction: self._on_direction_click(e, d))

        # Légende
        legend_frame = ttk.Frame(main_frame)
        legend_frame.grid(row=5, column=0, columnspan=2, pady=(10, 0))

        ttk.Label(legend_frame, text="🟢 Départ  ", font=('Arial', 10)).pack(side=tk.LEFT)
        ttk.Label(legend_frame, text="🔴 Arrivée  ", font=('Arial', 10)).pack(side=tk.LEFT)
        ttk.Label(legend_frame, text="⬛ Mur", font=('Arial', 10)).pack(side=tk.LEFT)

    def _draw_grid(self):
        """Dessine la grille de jeu."""
        self.grid_canvas.delete('all')

        # Dessiner les cases
        for y in range(self.GRID_SIZE):
            for x in range(self.GRID_SIZE):
                x1 = x * self.CELL_SIZE
                y1 = y * self.CELL_SIZE
                x2 = x1 + self.CELL_SIZE
                y2 = y1 + self.CELL_SIZE

                cell_type = self.game.grid[y][x]

                # Couleur de la case
                if cell_type == CellType.WALL:
                    color = '#424242'
                elif cell_type == CellType.START:
                    color = '#4CAF50'
                elif cell_type == CellType.END:
                    color = '#F44336'
                else:
                    # Damier
                    color = '#FAFAFA' if (x + y) % 2 == 0 else '#E0E0E0'

                self.grid_canvas.create_rectangle(x1, y1, x2, y2,
                                                 fill=color, outline='#9E9E9E',
                                                 tags=f'cell_{x}_{y}')

                # Étiquette de la case
                label = f"{chr(65 + x)}{y + 1}"
                self.grid_canvas.create_text(x1 + 5, y1 + 5,
                                            text=label,
                                            font=('Arial', 8),
                                            fill='#757575',
                                            anchor=tk.NW)

                # Symboles pour départ et arrivée
                if cell_type == CellType.START:
                    self.grid_canvas.create_text(x1 + self.CELL_SIZE // 2,
                                                y1 + self.CELL_SIZE // 2,
                                                text='🟢',
                                                font=('Arial', 32),
                                                tags='start_marker')
                elif cell_type == CellType.END:
                    self.grid_canvas.create_text(x1 + self.CELL_SIZE // 2,
                                                y1 + self.CELL_SIZE // 2,
                                                text='🎯',
                                                font=('Arial', 32),
                                                tags='end_marker')

    def _draw_player(self, x: int, y: int, color: str = '#2196F3'):
        """Dessine le pion du joueur."""
        self.grid_canvas.delete('player')

        cx = x * self.CELL_SIZE + self.CELL_SIZE // 2
        cy = y * self.CELL_SIZE + self.CELL_SIZE // 2
        radius = self.CELL_SIZE // 3

        self.grid_canvas.create_oval(cx - radius, cy - radius,
                                     cx + radius, cy + radius,
                                     fill=color, outline='#1976D2',
                                     width=3, tags='player')

    def _update_ui(self):
        """Met à jour l'interface."""
        # Mettre à jour la séquence
        for i, slot in enumerate(self.sequence_slots):
            if i < len(self.game.selected_moves):
                slot.set_direction(self.game.selected_moves[i])
            else:
                slot.clear()

        # Mettre à jour les boutons de direction
        for direction, btn in self.arrow_buttons.items():
            is_available = direction in self.game.available_moves
            btn.set_active(is_available)

    def _on_direction_click(self, event, direction: Direction):
        """Gestion du clic sur une direction."""
        if self.animating:
            return

        if self.game.add_move(direction):
            self._update_ui()

    def _on_slot_click(self, event, index: int):
        """Gestion du clic sur un slot de séquence."""
        if self.animating:
            return

        if index < len(self.game.selected_moves):
            # Retirer ce mouvement
            self.game.remove_move(index)
            self._update_ui()

    def _reset_sequence(self):
        """Réinitialise la séquence."""
        if self.animating:
            return

        self.game.reset_moves()
        self._update_ui()
        self._draw_grid()  # Effacer le joueur

    def _new_level(self):
        """Génère un nouveau niveau."""
        if self.animating:
            return

        level_config = self.generator.generate_level()
        self.game = GameLogic(level_config)
        self._draw_grid()
        self._update_ui()

    def _execute_sequence(self):
        """Exécute la séquence de mouvements avec animation."""
        if self.animating or not self.game.selected_moves:
            return

        self.animating = True
        self.execute_btn.config(state='disabled')
        self.reset_btn.config(state='disabled')
        self.new_level_btn.config(state='disabled')

        # Simuler les mouvements
        success, path, collision_step = self.game.simulate_moves(self.game.selected_moves)

        # Animer le déplacement
        self._animate_path(path, collision_step, success)

    def _animate_path(self, path: List[Tuple[int, int]], collision_step: Optional[int], success: bool):
        """Anime le déplacement du joueur."""
        def animate_step(step: int):
            if step >= len(path):
                # Animation terminée
                if success:
                    self._show_victory()
                elif collision_step is not None:
                    self._show_collision()
                else:
                    self._show_failure()

                self.animating = False
                self.execute_btn.config(state='normal')
                self.reset_btn.config(state='normal')
                self.new_level_btn.config(state='normal')
                return

            x, y = path[step]

            # Vérifier si c'est l'étape de collision
            if collision_step is not None and step == len(path) - 1:
                # Clignotement rouge pour la collision
                self._blink_collision(x, y)
            else:
                self._draw_player(x, y)
                # Planifier la prochaine étape
                self.root.after(self.animation_speed, lambda: animate_step(step + 1))

        # Commencer l'animation
        animate_step(0)

    def _blink_collision(self, x: int, y: int, blinks: int = 3):
        """Fait clignoter le joueur en rouge."""
        def blink_step(count: int, visible: bool):
            if count >= blinks * 2:
                # Fin du clignotement
                self._draw_grid()
                self._show_collision()
                self.animating = False
                self.execute_btn.config(state='normal')
                self.reset_btn.config(state='normal')
                self.new_level_btn.config(state='normal')
                return

            if visible:
                self._draw_player(x, y, color='#F44336')  # Rouge
            else:
                self.grid_canvas.delete('player')

            self.root.after(200, lambda: blink_step(count + 1, not visible))

        blink_step(0, True)

    def _show_victory(self):
        """Affiche le message de victoire."""
        self._draw_grid()
        messagebox.showinfo("Victoire ! 🎉",
                          "Félicitations ! Vous avez atteint l'arrivée !\n\n"
                          "Voulez-vous essayer un nouveau niveau ?")
        self._new_level()

    def _show_collision(self):
        """Affiche le message de collision."""
        messagebox.showwarning("Collision ! 💥",
                             "Vous avez heurté un mur !\n\n"
                             "La séquence a été réinitialisée.")
        self._reset_sequence()

    def _show_failure(self):
        """Affiche le message d'échec."""
        messagebox.showinfo("Raté ! 😕",
                          "Vous n'avez pas atteint l'arrivée.\n\n"
                          "Essayez une autre combinaison !")
        self._draw_grid()


def main():
    """Point d'entrée principal."""
    root = tk.Tk()

    # Style
    style = ttk.Style()
    style.theme_use('clam')

    # Créer le jeu
    app = GameGUI(root)

    # Centrer la fenêtre
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')

    root.mainloop()


if __name__ == '__main__':
    main()
