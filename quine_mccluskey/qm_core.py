# qm_core.py – Contains the core Quine-McCluskey algorithm in a class

from itertools import combinations

class QuineMcCluskey:
    def __init__(self, num_vars):
        self.num_vars = num_vars
        self.steps = []  # For storing steps

    def _get_binary(self, n):
        return format(n, f"0{self.num_vars}b")

    def _combine(self, a, b):
        diff = 0
        combined = ''
        for i in range(len(a)):
            if a[i] != b[i]:
                diff += 1
                combined += '-'
            else:
                combined += a[i]
        return combined if diff == 1 else None

    def _group_terms(self, terms):
        groups = {}
        for m in terms:
            b = self._get_binary(m)
            ones = b.count('1')
            groups.setdefault(ones, []).append((b, (m,)))   # Uses tuple
        self.steps.append(("Initial Grouping", dict(groups)))  
        return groups

    def minimize(self, minterms, dontcares):
        terms = sorted(set(minterms + dontcares))
        groups = self._group_terms(terms)
        prime_implicants = set()

        while True:
            next_groups = {}
            marked = set()
            keys = sorted(groups.keys())

            for i in range(len(keys) - 1):
                for term1 in groups[keys[i]]:
                    for term2 in groups[keys[i+1]]:
                        combined = self._combine(term1[0], term2[0])
                        if combined:
                            marked.add(term1)
                            marked.add(term2)
                            new = (combined, tuple(sorted(set(term1[1] + term2[1]))))  # Using tuple instead of list
                            next_groups.setdefault(combined.count('1'), []).append(new)

            for group in groups.values():
                for term in group:
                    if term not in marked:
                        prime_implicants.add(term)

            self.steps.append(("New Combination Round", dict(next_groups)))
            if not next_groups:
                break
            groups = next_groups

        self.steps.append(("Prime Implicants", list(prime_implicants)))
        return self._extract_essential_pis(prime_implicants, minterms)

    def _extract_essential_pis(self, prime_implicants, minterms):
        chart = {m: [] for m in minterms}
        for pi in prime_implicants:
            for m in minterms:
                b = self._get_binary(m)
                if all(pi[0][i] == b[i] or pi[0][i] == '-' for i in range(self.num_vars)):
                    chart[m].append(pi)
        self.steps.append(("Prime Implicant Chart", chart))

        essentials = []
        for m in chart:
            if len(chart[m]) == 1:
                pi = chart[m][0]
                if pi not in essentials:
                    essentials.append(pi)
        
        self.steps.append(("Essential Prime Implicants", essentials))
        return essentials, prime_implicants
