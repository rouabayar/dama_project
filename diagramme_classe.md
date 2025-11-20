# Diagramme de Classes - Jeu de Dames avec Patterns de Conception

```mermaid
classDiagram
    %% ============ PATTERN OBSERVER ============
    class Subject {
        <<abstract>>
        -List~Observer~ observers
        +attach(observer: Observer) void
        +detach(observer: Observer) void
        +notify(event_type: str, data: dict) void
    }
    
    class Observer {
        <<interface>>
        +update(subject: Subject, event_type: str, data: dict) void
    }
    
    class ScoreObserver {
        -List~str~ logs
        -Dict scores
        +update(subject, event_type, data) void
        +get_score(color: str) int
        +reset() void
    }
    
    class MoveObserver {
        -List~dict~ move_history
        +update(subject, event_type, data) void
        +get_last_moves(count: int) List
    }
    
    class GameObserver {
        +update(subject, event_type, data) void
    }
    
    Subject --> Observer : notifie
    Observer <|.. ScoreObserver : implémente
    Observer <|.. MoveObserver : implémente
    Observer <|.. GameObserver : implémente
    
    %% ============ PATTERN STATE ============
    class GameState {
        <<abstract>>
        +handle_events(events)* void
        +update()* void
        +render(win)* void
    }
    
    class MenuState {
        -List~Button~ buttons
        +handle_events(events) void
        +update() void
        +render(win) void
    }
    
    class PlayState {
        -Board board
        -str current_player
        +handle_events(events) void
        +update() void
        +render(win) void
        +switch_player() void
    }
    
    class GameOverState {
        -str winner
        -List~Button~ buttons
        +handle_events(events) void
        +update() void
        +render(win) void
    }
    
    GameState <|-- MenuState : hérite
    GameState <|-- PlayState : hérite
    GameState <|-- GameOverState : hérite
    
    %% ============ PATTERN DECORATOR ============
    class PieceComponent {
        <<abstract>>
        +draw(win, square_size)* void
        +get_valid_moves(board)* dict
        +row* int
        +col* int
        +color* str
        +is_king* bool
    }
    
    class PieceDecorator {
        <<abstract>>
        -PieceComponent _piece
        +draw(win, square_size) void
        +get_valid_moves(board) dict
        +make_king() void
        +row int
        +col int
        +color str
        +is_king bool
    }
    
    class BasePieceDecorator {
        -bool _is_base
        +draw(win, square_size) void
        +promote_to_king() KingPieceDecorator
    }
    
    class KingPieceDecorator {
        -bool _is_king
        +draw(win, square_size) void
        +is_king bool
    }
    
    class EnhancedPieceDecorator {
        -str enhancement_type
        -float pulse_time
        +draw(win, square_size) void
    }
    
    PieceComponent <|-- PieceDecorator : implémente
    PieceDecorator <|-- BasePieceDecorator : hérite
    PieceDecorator <|-- KingPieceDecorator : hérite
    PieceDecorator <|-- EnhancedPieceDecorator : hérite
    PieceDecorator o-- PieceComponent : décore
    
    %% ============ PATTERN FACTORY ============
    class PieceFactory {
        +create_piece(row, col, color) BasePieceDecorator
        +create_king_piece(row, col, color) KingPieceDecorator
    }
    
    class AbstractPieceFactory {
        <<abstract>>
        +create_piece(row, col, color)* PieceDecorator
    }
    
    class StandardPieceFactory {
        +create_piece(row, col, color) BasePieceDecorator
    }
    
    class KingPieceFactory {
        +create_piece(row, col, color) KingPieceDecorator
    }
    
    class EnhancedPieceFactory {
        -str enhancement_type
        +create_piece(row, col, color) EnhancedPieceDecorator
    }
    
    AbstractPieceFactory <|-- StandardPieceFactory : hérite
    AbstractPieceFactory <|-- KingPieceFactory : hérite
    AbstractPieceFactory <|-- EnhancedPieceFactory : hérite
    PieceFactory ..> BasePieceDecorator : crée
    StandardPieceFactory ..> BasePieceDecorator : crée
    KingPieceFactory ..> KingPieceDecorator : crée
    EnhancedPieceFactory ..> EnhancedPieceDecorator : crée
    
    %% ============ PATTERN COMPOSITE ============
    class BoardComponent {
        <<abstract>>
        +render(win, square_size)* void
        +add(component: BoardComponent)* void
        +remove(component: BoardComponent)* void
    }
    
    class Square {
        -int row
        -int col
        -Piece piece
        +render(win, square_size) void
        +add(component) void
        +remove(component) void
    }
    
    class PieceGroup {
        -List~BoardComponent~ components
        +render(win, square_size) void
        +add(component: BoardComponent) void
        +remove(component: BoardComponent) void
    }
    
    class BoardSection {
        -List~BoardComponent~ components
        +render(win, square_size) void
        +add(component: BoardComponent) void
        +remove(component: BoardComponent) void
    }
    
    class FullBoard {
        -List~BoardSection~ sections
        +render(win, square_size) void
        +add(component: BoardComponent) void
        +remove(component: BoardComponent) void
    }
    
    BoardComponent <|-- Square : implémente
    BoardComponent <|-- PieceGroup : implémente
    BoardComponent <|-- BoardSection : implémente
    BoardComponent <|-- FullBoard : implémente
    PieceGroup o-- BoardComponent : contient
    BoardSection o-- BoardComponent : contient
    FullBoard o-- BoardSection : contient
    
    %% ============ MODÈLES DU JEU ============
    class Board {
        -List~List~ board
        -PieceFactory factory
        -str winner
        -Piece selected
        -dict valid_moves
        -int red_pieces
        -int gray_pieces
        -Piece must_capture
        +draw(win) void
        +handle_click(x, y, color) tuple
        +get_valid_moves(piece) dict
        +move(piece, row, col) void
        +check_win() void
        -_create_pieces() void
        -_move(piece, row, col) void
        -_get_capture_moves(piece) dict
        -_get_normal_moves(piece) dict
        -_traverse_left(...) dict
        -_traverse_right(...) dict
    }
    
    class Piece {
        -int row
        -int col
        -str color
        -bool king
        -PieceState state
        -List _move_history
        +make_king() Piece
        +is_king() bool
        +move(row, col) void
        +draw(win, square_size) void
        +get_move_count() int
    }
    
    class PieceState {
        <<abstract>>
        -Piece piece
        +is_king()* bool
        +can_move_backward()* bool
        +get_max_move_distance()* int
        +get_move_directions() tuple
    }
    
    class NormalState {
        +is_king() bool
        +can_move_backward() bool
        +get_max_move_distance() int
    }
    
    class KingState {
        +is_king() bool
        +can_move_backward() bool
        +get_max_move_distance() int
    }
    
    class Player {
        -str color
        -int pieces_count
        +update(subject, event_type, data) void
    }
    
    Subject <|-- Board : hérite
    Board o-- PieceFactory : utilise
    Board --> Piece : contient
    Piece --> PieceState : a un état
    PieceState <|-- NormalState : hérite
    PieceState <|-- KingState : hérite
    Observer <|.. Player : implémente
    PieceComponent <|.. Piece : implémente
    
    %% ============ INTERFACE UTILISATEUR ============
    class Button {
        -int x
        -int y
        -int width
        -int height
        -str text
        -tuple color
        +draw(win) void
        +is_clicked(pos) bool
    }
    
    class Colors {
        +tuple RED
        +tuple GRAY
        +tuple GOLD
        +tuple BLACK
        +tuple WHITE
    }
    
    class Effects {
        +draw_glow(win, pos, radius, color) void
        +draw_shadow(win, pos, radius) void
    }
    
    MenuState --> Button : utilise
    GameOverState --> Button : utilise
    
    %% ============ APPLICATION PRINCIPALE ============
    class Main {
        -Surface WIN
        -int FPS
        -GameState current_state
        +main() void
        +run() void
    }
    
    Main --> GameState : gère
    PlayState --> Board : contient
    Board --> ScoreObserver : notifie
    Board --> MoveObserver : notifie
    
    %% ============ NOTES ============
    note for Board "Logique Principale du Jeu\n- Gère le plateau 8x8\n- Applique les règles des Dames\n- Captures obligatoires\n- Multi-sauts\n- Promotion en Dame\n- Détection de victoire"
    
    note for Piece "Pièce du Jeu\n- Position (row, col)\n- Couleur (rouge/gris)\n- État (normale/dame)\n- Historique des mouvements\n- Dessine avec couronne si dame"
    
    note for PieceState "Pattern State pour les Pièces\n- NormalState: Avant uniquement\n- KingState: Toutes directions\n- Change le comportement"
    
    note for Subject "Pattern Observer\n- Notifie les changements\n- Événements: déplacement\n  capture, promotion, fin"
    
    note for PieceDecorator "Pattern Decorator\n- Ajoute des responsabilités\n- BasePiece: pièce standard\n- KingPiece: avec couronne\n- EnhancedPiece: effets visuels"
    
    note for GameState "Pattern State pour le Jeu\n- Menu: écran d'accueil\n- Play: jeu en cours\n- GameOver: fin de partie"
```

## Légende

| Couleur/Type | Signification |
|-------------|---------------|
| **Patterns de Conception** | Observer, State, Decorator, Factory, Composite |
| **Modèles Métier** | Board, Piece, PieceState, Player |
| **Interface Utilisateur** | Button, Colors, Effects |

## Règles du Jeu de Dames

- ✅ **Pièces normales**: avancent uniquement
- ✅ **Dames**: avancent et reculent
- ✅ **Captures obligatoires**: si une capture est possible, elle doit être effectuée
- ✅ **Multi-sauts**: dans la direction autorisée selon le type de pièce
- ✅ **Promotion à la ligne opposée**: transformation en dame

## Patterns de Conception Utilisés

### 1. Observer Pattern
- **Subject** (Board) notifie les observateurs des événements du jeu
- **Observers** (ScoreObserver, MoveObserver, Player) réagissent aux changements

### 2. State Pattern
- **GameState** définit les états du jeu (Menu, Play, GameOver)
- **PieceState** définit le comportement des pièces (Normal, King)

### 3. Decorator Pattern
- **PieceDecorator** ajoute des fonctionnalités aux pièces
- Hiérarchie: BasePiece → KingPiece → EnhancedPiece

### 4. Factory Pattern
- **PieceFactory** crée les pièces avec les bons décorateurs
- Factories spécialisées pour différents types de pièces

### 5. Composite Pattern
- **BoardComponent** permet de composer le plateau en hiérarchie
- Structure: Square → PieceGroup → BoardSection → FullBoard
