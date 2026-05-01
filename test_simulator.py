"""Модуль с тестами для симуляции жизни"""

import pytest
from organism import Predator, Herbivore, Plant
from ecosystem import Ecosystem
import config


class TestOrganism:
    """Тесты для классов организмов"""
    
    def test_predator_creation(self):
        predator = Predator("ТестХищник")
        assert predator.name == "ТестХищник"
        assert predator.energy == config.INITIAL_PREDATOR_ENERGY
        assert predator.is_alive() == True
    
    def test_herbivore_creation(self):
        herbivore = Herbivore("ТестТравоядный")
        assert herbivore.name == "ТестТравоядный"
        assert herbivore.energy == config.INITIAL_HERBIVORE_ENERGY
        assert herbivore.is_alive() == True
    
    def test_plant_creation(self):
        plant = Plant("ТестРастение")
        assert plant.name == "ТестРастение"
        assert plant.energy == config.INITIAL_PLANT_ENERGY
    
    def test_decrease_energy(self):
        predator = Predator("ТестХищник", 50)
        predator.decrease_energy(30)
        assert predator.energy == 20
        assert predator.is_alive() == True
        
        predator.decrease_energy(30)
        assert predator.is_alive() == False
    
    def test_increase_energy(self):
        herbivore = Herbivore("ТестТравоядный", 30)
        herbivore.increase_energy(20)
        assert herbivore.energy == 50
    
    def test_reproduction(self):
        predator = Predator("ТестХищник", 100)
        # Может размножаться при достаточной энергии
        assert predator.can_reproduce() == True
        
        predator.energy = 30
        assert predator.can_reproduce() == False


class TestEcosystem:
    """Тесты для класса экосистемы"""
    
    def test_add_and_remove_organism(self):
        eco = Ecosystem()
        predator = Predator("Волк")
        
        eco.add_organism(predator)
        assert len(eco.organisms) == 1
        
        eco.remove_organism(predator)
        assert len(eco.organisms) == 0
    
    def test_find_prey(self):
        eco = Ecosystem()
        predator = Predator("Волк")
        herbivore = Herbivore("Заяц")
        
        eco.add_organism(predator)
        eco.add_organism(herbivore)
        
        prey = eco.find_prey()
        assert prey is not None
        assert isinstance(prey, Herbivore)
    
    def test_find_plant(self):
        eco = Ecosystem()
        plant = Plant("Трава")
        eco.add_organism(plant)
        
        found_plant = eco.find_plant()
        assert found_plant is not None
        assert isinstance(found_plant, Plant)
    
    def test_simulate_day(self):
        eco = Ecosystem()
        predator = Predator("Волк", 100)
        herbivore = Herbivore("Заяц", 80)
        plant = Plant("Трава", 50)
        
        eco.add_organism(predator)
        eco.add_organism(herbivore)
        eco.add_organism(plant)
        
        initial_count = len(eco.organisms)
        eco.simulate_day()
        
        # Проверяем, что симуляция дня прошла без ошибок
        assert eco.day_count == 1
        assert len(eco.statistics["predators"]) == 1


class TestEcosystemInteractions:
    """Тесты взаимодействий в экосистеме"""
    
    def test_predator_eats_herbivore(self):
        eco = Ecosystem()
        predator = Predator("Волк", 50)
        herbivore = Herbivore("Заяц", 30)
        
        eco.add_organism(predator)
        eco.add_organism(herbivore)
        
        # Симулируем охоту
        predator.daily_action(eco)
        
        # Проверяем, что энергия хищника увеличилась или жертва умерла
        assert predator.energy > 50 or not herbivore.is_alive()
    
    def test_herbivore_eats_plant(self):
        eco = Ecosystem()
        herbivore = Herbivore("Заяц", 30)
        plant = Plant("Трава", 20)
        
        eco.add_organism(herbivore)
        eco.add_organism(plant)
        
        initial_herbivore_energy = herbivore.energy
        herbivore.daily_action(eco)
        
        # Энергия травоядного увеличилась или растение уменьшилось
        assert herbivore.energy > initial_herbivore_energy or plant.energy < 20
    
    def test_starvation(self):
        organism = Herbivore("Голодный", 5)
        assert organism.is_alive() == True
        
        organism.decrease_energy(10)
        assert organism.is_alive() == False


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])