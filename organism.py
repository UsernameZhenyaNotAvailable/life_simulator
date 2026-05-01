"""Модуль с классами организмов для симуляции экосистемы"""

from abc import ABC, abstractmethod
import random
from typing import Optional
import config


class Organism(ABC):
    """Абстрактный базовый класс для всех организмов"""
    
    def __init__(self, name: str, energy: float, species: str):
        self.name = name
        self.energy = energy
        self.species = species
        self.age = 0
        self.is_alive_flag = True
    
    @abstractmethod
    def daily_action(self, ecosystem) -> None:
        """Абстрактный метод для ежедневных действий организма"""
        pass
    
    def decrease_energy(self, amount: float) -> None:
        """Уменьшает энергию организма"""
        self.energy -= amount
        if self.energy <= 0:
            self.die()
    
    def increase_energy(self, amount: float) -> None:
        """Увеличивает энергию организма"""
        self.energy += amount
        print(f"  {self.name} +{amount} энергии. Теперь: {self.energy:.1f}")
    
    def die(self) -> None:
        """Обработка смерти организма"""
        self.is_alive_flag = False
        print(f"  💀 {self.name} умер(ла)")
    
    def is_alive(self) -> bool:
        """Проверяет, жив ли организм"""
        return self.is_alive_flag and self.energy > 0
    
    def can_reproduce(self) -> bool:
        """Проверяет, может ли организм размножаться"""
        return self.energy >= config.MIN_ENERGY_FOR_REPRODUCTION
    
    def reproduce(self) -> Optional['Organism']:
        """Пытается создать потомка"""
        if self.can_reproduce() and random.random() < config.REPRODUCTION_CHANCE:
            self.energy -= config.REPRODUCTION_ENERGY_COST
            return self.create_offspring()
        return None
    
    @abstractmethod
    def create_offspring(self) -> 'Organism':
        """Создает потомка (должен быть реализован в подклассах)"""
        pass


class Predator(Organism):
    """Класс хищника (охотится на травоядных)"""
    
    def __init__(self, name: str, energy: float = config.INITIAL_PREDATOR_ENERGY):
        super().__init__(name, energy, "Хищник")
    
    def daily_action(self, ecosystem) -> None:
        """Действия хищника: охота или размножение"""
        if not self.is_alive():
            return
        
        # Потеря энергии за день
        self.decrease_energy(config.ENERGY_LOSS_PER_DAY)
        
        if not self.is_alive():
            return
        
        # Попытка охоты
        prey = ecosystem.find_prey()
        if prey:
            print(f"  🦁 {self.name} охотится на {prey.name}")
            hunt_success = random.random() > 0.3  # 70% успеха
            if hunt_success:
                self.increase_energy(config.HUNT_ENERGY_GAIN)
                prey.die()
                ecosystem.remove_organism(prey)
            else:
                print(f"  ❌ Охота {self.name} не удалась!")
        
        # Попытка размножения
        offspring = self.reproduce()
        if offspring:
            ecosystem.add_organism(offspring)
            print(f"  🍼 {self.name} родил потомка {offspring.name}!")
    
    def create_offspring(self) -> 'Predator':
        """Создает потомка-хищника"""
        return Predator(f"{self.name}_детеныш", energy=config.INITIAL_PREDATOR_ENERGY // 2)


class Herbivore(Organism):
    """Класс травоядного (ест растения)"""
    
    def __init__(self, name: str, energy: float = config.INITIAL_HERBIVORE_ENERGY):
        super().__init__(name, energy, "Травоядное")
    
    def daily_action(self, ecosystem) -> None:
        """Действия травоядного: поедание растений или размножение"""
        if not self.is_alive():
            return
        
        # Потеря энергии за день
        self.decrease_energy(config.ENERGY_LOSS_PER_DAY)
        
        if not self.is_alive():
            return
        
        # Поиск и поедание растений
        plant = ecosystem.find_plant()
        if plant:
            print(f"  🐇 {self.name} ест {plant.name}")
            self.increase_energy(config.EAT_PLANT_ENERGY_GAIN)
            plant.decrease_energy(config.EAT_PLANT_ENERGY_GAIN)
            if not plant.is_alive():
                ecosystem.remove_organism(plant)
        
        # Попытка размножения
        offspring = self.reproduce()
        if offspring:
            ecosystem.add_organism(offspring)
            print(f"  🍼 {self.name} родил потомка {offspring.name}!")
    
    def create_offspring(self) -> 'Herbivore':
        """Создает потомка-травоядного"""
        return Herbivore(f"{self.name}_детеныш", energy=config.INITIAL_HERBIVORE_ENERGY // 2)


class Plant(Organism):
    """Класс растения (растет на солнце)"""
    
    def __init__(self, name: str, energy: float = config.INITIAL_PLANT_ENERGY):
        super().__init__(name, energy, "Растение")
    
    def daily_action(self, ecosystem) -> None:
        """Действия растения: фотосинтез"""
        if not self.is_alive():
            return
        
        # Рост растения
        growth = random.uniform(0, config.PLANT_GROWTH_RATE)
        new_energy = min(self.energy + growth, config.MAX_PLANT_ENERGY)
        
        if new_energy > self.energy:
            print(f"  🌱 {self.name} выросло на {new_energy - self.energy:.1f} энергии")
            self.energy = new_energy
        
        # Растения не теряют энергию сами, но их могут съесть
        # Растения размножаются спорами/семенами
        if self.energy > 30 and random.random() < 0.2:
            offspring = Plant(f"{self.name}_росток", energy=10)
            ecosystem.add_organism(offspring)
            print(f"  🌿 Новое растение {offspring.name} проросло!")
    
    def create_offspring(self) -> 'Plant':
        """Создает потомка-растение"""
        return Plant(f"{self.name}_семя", energy=15)