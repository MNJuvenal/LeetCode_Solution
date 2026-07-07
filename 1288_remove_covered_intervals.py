"""
LeetCode 1288 - Remove Covered Intervals
=========================================

Difficulté : Medium
Topics : Array, Sorting, Greedy
Lien : https://leetcode.com/problems/remove-covered-intervals/

Énoncé
------
On dispose d'un tableau `intervals` où intervals[i] = [l_i, r_i] représente
l'intervalle [l_i, r_i).

Un intervalle [a, b) est dit "couvert" par [c, d) si et seulement si :
    c <= a  ET  b <= d

Objectif : retourner le nombre d'intervalles restants après avoir supprimé
tous les intervalles couverts par un autre.

Exemples
--------
Exemple 1 :
    Input  : intervals = [[1,4],[3,6],[2,8]]
    Output : 2
    Explication : [3,6] est couvert par [2,8], donc supprimé.

Exemple 2 :
    Input  : intervals = [[1,4],[2,3]]
    Output : 1
    Explication : [2,3] est couvert par [1,4].

Contraintes
-----------
    1 <= intervals.length <= 1000
    intervals[i].length == 2
    0 <= l_i < r_i <= 10^5
    Tous les intervalles donnés sont uniques.
"""


class SolutionNaive(object):
    """
    Approche naïve - O(n²)
    ----------------------
    Pour chaque intervalle j, on cherche s'il existe un AUTRE intervalle i
    qui le couvre. Si oui, on décrémente le compteur.

    Complexité :
        - Temps : O(n²)
        - Espace : O(1)

    Acceptable ici car n <= 1000.
    """

    def removeCoveredIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        n = len(intervals)
        count = n

        for j in range(n):
            for i in range(n):
                # Ne pas comparer un intervalle avec lui-même
                if i == j:
                    continue

                # intervals[j] est-il couvert par intervals[i] ?
                # Condition : intervals[i][0] <= intervals[j][0]
                #        ET  intervals[j][1] <= intervals[i][1]
                if (intervals[i][0] <= intervals[j][0]
                        and intervals[j][1] <= intervals[i][1]):
                    count -= 1
                    # Une fois qu'on a trouvé un couvreur pour j,
                    # inutile d'en chercher d'autres
                    break

        return count


class Solution(object):
    """
    Approche optimale - O(n log n)
    ------------------------------
    Idée : trier astucieusement pour ne parcourir qu'une seule fois.

    Tri : borne gauche croissante, puis borne droite DÉCROISSANTE en cas
    d'égalité de la borne gauche.

    Pourquoi ce tri ?
    -----------------
    Après ce tri, pour tout intervalle courant :
        - Sa borne gauche est >= à celles vues avant
          => la condition "c <= a" du couvert est automatiquement satisfaite
             vis-à-vis des intervalles précédents.
        - Il suffit donc de vérifier si sa borne droite est <= à la borne
          droite maximale vue jusqu'ici.

    Cas des égalités sur la borne gauche :
    --------------------------------------
    Exemple : [1, 5] et [1, 3]
        - On veut voir [1, 5] AVANT [1, 3] pour que [1, 3] soit détecté
          comme couvert.
        - D'où le tri par borne droite DÉCROISSANTE en cas d'égalité.

    Complexité :
        - Temps : O(n log n) pour le tri
        - Espace : O(1) (hors coût du tri en place)
    """

    def removeCoveredIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        # Tri : borne gauche croissante, borne droite décroissante
        intervals.sort(key=lambda x: (x[0], -x[1]))

        count = 0
        max_right = 0

        for left, right in intervals:
            if right > max_right:
                # Cet intervalle étend vers la droite : non couvert
                count += 1
                max_right = right
            # Sinon : right <= max_right => intervalle couvert, on l'ignore

        return count


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    test_cases = [
        # (input, expected_output)
        ([[1, 4], [3, 6], [2, 8]], 2),
        ([[1, 4], [2, 3]], 1),
        ([[1, 2], [1, 4], [3, 4]], 1),
        ([[1, 4], [1, 5], [2, 6]], 2),
        ([[1, 4], [1, 5], [2, 5], [2, 6]], 2),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], 4),  # aucun couvert
        ([[1, 8], [2, 7], [3, 6], [4, 5]], 1),  # tous couverts par [1,8]
    ]

    print("=" * 60)
    print("Test de l'approche NAÏVE - O(n²)")
    print("=" * 60)
    sol_naive = SolutionNaive()
    for intervals, expected in test_cases:
        # Copie car la liste peut être modifiée par le tri interne
        result = sol_naive.removeCoveredIntervals([lst[:] for lst in intervals])
        status = "OK" if result == expected else "KO"
        print(f"[{status}] Input: {intervals}")
        print(f"       Got: {result}, Expected: {expected}")

    print()
    print("=" * 60)
    print("Test de l'approche OPTIMALE - O(n log n)")
    print("=" * 60)
    sol = Solution()
    for intervals, expected in test_cases:
        result = sol.removeCoveredIntervals([lst[:] for lst in intervals])
        status = "OK" if result == expected else "KO"
        print(f"[{status}] Input: {intervals}")
        print(f"       Got: {result}, Expected: {expected}")
