% СЕКЦИЯ 1: Факты с одним аргументом (Онтология мира)

% Персонажи (Пираты)

pirate('Jack Sparrow').
pirate('Hector Barbossa').
pirate('Anne Bonny').
pirate('Blackbeard').
pirate('Calico Jack').
pirate('Mary Read').
pirate('Stede Bonnet').
pirate('Charles Vane').

% Локации (Острова)

island('Tortuga').
island('Port Royal').
island('Nassau').
island('Isla de Muerta').
island('Shipwreck Cove').
island('Devil''s Anvil').

% Корабли

ship('The Black Pearl').
ship('The Queen Anne''s Revenge').
ship('The Jolly Mon').
ship('The Ranger').
ship('The Sea Serpent').

% Типы сокровищ

treasure_type('gold coins').
treasure_type('ancient artifact').
treasure_type('precious gems').
treasure_type('rare spices').
treasure_type('sunken treasure').

% Навыки пиратов

skill('swordsmanship').
skill('navigation').
skill('artillery').
skill('charisma').
skill('treasure hunting').
skill('medicine').
skill('ship repair').

% Предметы

item('compass').
item('treasure map').
item('cutlass').
item('flintlock pistol').
item('spyglass').
item('medicine kit').
item('ship repair tools').

% СЕКЦИЯ 2: Факты с двумя аргументами (Свойства и отношения)

% Командная структура: ship_captain(Корабль, Капитан)

ship_captain('The Black Pearl', 'Jack Sparrow').
ship_captain('The Queen Anne''s Revenge', 'Blackbeard').
ship_captain('The Jolly Mon', 'Calico Jack').
ship_captain('The Ranger', 'Charles Vane').
ship_captain('The Sea Serpent', 'Stede Bonnet').

% Принадлежность к кораблю: crew_member(Пират, Корабль)

crew_member('Hector Barbossa', 'The Black Pearl').
crew_member('Anne Bonny', 'The Jolly Mon').
crew_member('Mary Read', 'The Jolly Mon').
crew_member('Stede Bonnet', 'The Sea Serpent').

% Капитан также является членом экипажа

crew_member(Pirate, Ship) :- ship_captain(Ship, Pirate).

% Расположение пирата: located_at(Пират, Остров)

located_at('Jack Sparrow', 'Tortuga').
located_at('Hector Barbossa', 'Isla de Muerta').
located_at('Anne Bonny', 'Port Royal').
located_at('Blackbeard', 'Nassau').
located_at('Calico Jack', 'Port Royal').
located_at('Mary Read', 'Port Royal').
located_at('Stede Bonnet', 'Shipwreck Cove').
located_at('Charles Vane', 'Devil''s Anvil').

% Расположение корабля: ship_anchored_at(Корабль, Остров)

ship_anchored_at('The Black Pearl', 'Tortuga').
ship_anchored_at('The Queen Anne''s Revenge', 'Nassau').
ship_anchored_at('The Jolly Mon', 'Port Royal').
ship_anchored_at('The Ranger', 'Devil''s Anvil').
ship_anchored_at('The Sea Serpent', 'Shipwreck Cove').

% Владение предметом: owns(Пират, Предмет)

owns('Jack Sparrow', 'compass').
owns('Hector Barbossa', 'treasure map').
owns('Blackbeard', 'cutlass').
owns('Anne Bonny', 'flintlock pistol').
owns('Mary Read', 'spyglass').
owns('Stede Bonnet', 'medicine kit').
owns('Charles Vane', 'ship repair tools').

% Наличие навыка: has_skill(Пират, Навык)

has_skill('Jack Sparrow', 'charisma').
has_skill('Jack Sparrow', 'navigation').
has_skill('Hector Barbossa', 'treasure hunting').
has_skill('Blackbeard', 'artillery').
has_skill('Blackbeard', 'swordsmanship').
has_skill('Anne Bonny', 'swordsmanship').
has_skill('Mary Read', 'artillery').
has_skill('Calico Jack', 'navigation').
has_skill('Stede Bonnet', 'medicine').
has_skill('Charles Vane', 'ship repair').

% Сокровища на островах: island_has_treasure(Остров, ТипСокровищ)

island_has_treasure('Isla de Muerta', 'gold coins').
island_has_treasure('Shipwreck Cove', 'ancient artifact').
island_has_treasure('Nassau', 'precious gems').
island_has_treasure('Port Royal', 'rare spices').
island_has_treasure('Devil''s Anvil', 'sunken treasure').

% Опасности на островах: island_danger(Остров, Опасность)

island_danger('Devil''s Anvil', 'storm').
island_danger('Isla de Muerta', 'cursed').
island_danger('Nassau', 'royal navy patrol').

% Отношения между пиратами: ally(Пират1, Пират2) - союзники (симметричные)

ally('Jack Sparrow', 'Hector Barbossa').
ally('Hector Barbossa', 'Jack Sparrow').
ally('Anne Bonny', 'Mary Read').

ally('Mary Read', 'Anne Bonny').
ally('Calico Jack', 'Anne Bonny').
ally('Anne Bonny', 'Calico Jack').

% Отношения между пиратами: rival(Пират1, Пират2) - соперники (симметричные)

rival('Jack Sparrow', 'Blackbeard').
rival('Blackbeard', 'Charles Vane').
rival('Hector Barbossa', 'Blackbeard').

rival('Blackbeard', 'Jack Sparrow').
rival('Charles Vane', 'Blackbeard').
rival('Blackbeard', 'Hector Barbossa').

% СЕКЦИЯ 3: Правила (Логический вывод) - УПРОЩЕННАЯ ВЕРСИЯ

% Правило 1: Пират может использовать предмет, если он владеет им и у него есть соответствующий навык

can_use(Pirate, 'cutlass') :-
    owns(Pirate, 'cutlass'),
    has_skill(Pirate, 'swordsmanship').

can_use(Pirate, 'flintlock pistol') :-
    owns(Pirate, 'flintlock pistol'),
    has_skill(Pirate, 'artillery').

can_use(Pirate, 'spyglass') :-
    owns(Pirate, 'spyglass'),
    has_skill(Pirate, 'navigation').

can_use(Pirate, 'treasure map') :-
    owns(Pirate, 'treasure map'),
    has_skill(Pirate, 'treasure hunting').

can_use(Pirate, 'medicine kit') :-
    owns(Pirate, 'medicine kit'),
    has_skill(Pirate, 'medicine').

can_use(Pirate, 'ship repair tools') :-
    owns(Pirate, 'ship repair tools'),
    has_skill(Pirate, 'ship repair').

can_use(Pirate, 'compass') :-
    owns(Pirate, 'compass').

% Правило 2: Остров является безопасным для посещения конкретным пиратом

safe_island_for_pirate(Pirate, Island) :-
    island(Island),
    \+ (located_at(Threat, Island), 
        Threat \= Pirate,
        rival(Pirate, Threat)),
    \+ island_danger(Island, _).

% Правило 3: Пират готов к путешествию, если у него есть навигационные навыки и инструменты

ready_for_voyage(Pirate) :-
    has_skill(Pirate, 'navigation'),
    (owns(Pirate, 'compass'); owns(Pirate, 'spyglass')).

% Правило 4: Корабль хорошо укомплектован, если у его команды есть разнообразные навыки

well_equipped_ship(Ship) :-
    ship(Ship),
    crew_member(Pirate1, Ship), has_skill(Pirate1, 'navigation'),
    crew_member(Pirate2, Ship), has_skill(Pirate2, 'artillery'),
    crew_member(Pirate3, Ship), has_skill(Pirate3, 'medicine'),
    Pirate1 \= Pirate2, Pirate1 \= Pirate3, Pirate2 \= Pirate3.

% Правило 5: Найти всех пиратов на острове

pirates_on_island(Island, Pirate) :-
    located_at(Pirate, Island).

% Правило 6: Найти сокровища, доступные для пирата (на безопасных островах)

available_treasures_for_pirate(Pirate, Island, Treasure) :-
    safe_island_for_pirate(Pirate, Island),
    island_has_treasure(Island, Treasure).

% Правило 7: Пират может атаковать другой корабль, если у него есть артиллерист

can_attack_ship(Pirate) :-
    crew_member(Pirate, Ship),
    crew_member(Artilleryman, Ship),
    has_skill(Artilleryman, 'artillery'),
    Pirate \= Artilleryman.

% Правило 8: Найти потенциальных союзников для миссии

potential_mission_allies(MainPirate, Ally, Island) :-
    ally(MainPirate, Ally),
    located_at(Ally, Island),
    island_has_treasure(Island, _).

% Правило 9: Найти опасные острова для пирата (где есть враги или опасности)

dangerous_islands_for_pirate(Pirate, Island) :-
    island(Island),
    (
        (located_at(Threat, Island), Threat \= Pirate, rival(Pirate, Threat))
        ;
        island_danger(Island, _)
    ).

% СЕКЦИЯ 4: Вспомогательные правила для запросов

find_available_treasures(Pirate) :-
    findall(treasure(Island, Treasure), 
            available_treasures_for_pirate(Pirate, Island, Treasure), 
            Treasures),
    (Treasures == [] ->
        write('Доступных сокровищ нет'), nl
    ;
        write('Доступные сокровища для '), write(Pirate), write(':'), nl,
        print_treasures(Treasures)
    ).

print_treasures([]).
print_treasures([treasure(Island, Treasure)|Rest]) :-
    write('  Остров: '), write(Island), write(' -> Сокровище: '), write(Treasure), nl,
    print_treasures(Rest).