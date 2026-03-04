class Solution:
    # Спосіб 1: Оптимальний через set (Space-Time Tradeoff)
    # Часова складність: O(N), Просторова складність: O(N)
    def containsDuplicate_set(self, nums: list[int]) -> bool:
        seen = set() # Створюємо хеш-множину
        for num in nums:
            # Пошук у set працює миттєво за O(1)
            if num in seen:
                return True # Знайшли дублікат
            seen.add(num) # Додаємо нове число до множини
        return False

    # Спосіб 2: Через сортування
    # Часова складність: O(N log N), Просторова складність: O(1)
    def containsDuplicate_sort(self, nums: list[int]) -> bool:
        nums.sort() # Сортуємо масив
        # Проходимо по масиву і порівнюємо сусідні елементи
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False

# Тестування алгоритмів
sol = Solution()

# Тестові масиви з умови
test1 = [1, 2, 3, 1]
test2 = [1, 2, 3, 4]
test3 = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]

print("Перевірка Способу 1 (через set)")
print(f"Приклад 1 {test1}:", sol.containsDuplicate_set(test1.copy())) # True
print(f"Приклад 2 {test2}:", sol.containsDuplicate_set(test2.copy())) # False
print(f"Приклад 3 {test3}:", sol.containsDuplicate_set(test3.copy())) # True

print("\n Перевірка Способу 2 (через сортування)")
print(f"Приклад 1 {test1}:", sol.containsDuplicate_sort(test1.copy())) # True
print(f"Приклад 2 {test2}:", sol.containsDuplicate_sort(test2.copy())) # False
print(f"Приклад 3 {test3}:", sol.containsDuplicate_sort(test3.copy())) # True