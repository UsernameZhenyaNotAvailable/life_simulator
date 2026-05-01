"""Конфигурационные параметры симуляции"""

# Энергетические параметры
INITIAL_PREDATOR_ENERGY = 100
INITIAL_HERBIVORE_ENERGY = 80
INITIAL_PLANT_ENERGY = 50

# Энергетические затраты и gains
ENERGY_LOSS_PER_DAY = 10
HUNT_ENERGY_GAIN = 30
EAT_PLANT_ENERGY_GAIN = 20
REPRODUCTION_ENERGY_COST = 40

# Параметры размножения
MIN_ENERGY_FOR_REPRODUCTION = 60
REPRODUCTION_CHANCE = 0.3

# Параметры растений
PLANT_GROWTH_RATE = 5
MAX_PLANT_ENERGY = 100

# Параметры симуляции
SIMULATION_DAYS = 30
RANDOM_SEED = 42  # Для воспроизводимости результатов