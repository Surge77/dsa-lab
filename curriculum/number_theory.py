"""Curriculum entries for number theory and bit manipulation."""

from curriculum.schema import Complexity, Topic

C = Complexity

NUMBER_THEORY_TOPICS: list[Topic] = [
    Topic(
        slug="extended_gcd",
        name="GCD, extended GCD and modular inverse",
        family="Number theory / divisibility",
        module="Number_Theory.gcd",
        entry="extended_gcd",
        mental_model=(
            "gcd(a, b) = gcd(b, a mod b): any common divisor of a and b also divides the "
            "remainder. Tracking how each remainder is built from a and b gives x and y "
            "with a*x + b*y = gcd, and when the gcd is 1, x is a's inverse mod b."
        ),
        invariant="Every row (r, s, t) satisfies a*s + b*t == r.",
        complexity=C("O(1)", "O(log min(a, b))", "O(log min(a, b))", "O(1)"),
        use_when=(
            "Simplifying fractions, LCM, modular inverses for a non-prime modulus, "
            "solving a*x = c (mod m), the Chinese remainder theorem."
        ),
        avoid_when="The modulus is prime: pow(a, p - 2, p) is shorter (Fermat).",
        pitfalls=[
            "lcm(a, b) = a // gcd(a, b) * b; computing a * b first can overflow in fixed-width languages.",
            "An inverse exists only when gcd(a, m) == 1; check before using it.",
            "x may come back negative: reduce it with x % m.",
        ],
        see_also=["mod_pow_binomial", "sieve"],
        interview=[
            "Greatest Common Divisor of Strings (LC 1071)",
            "Water and Jug Problem (LC 365)",
            "Fraction Addition and Subtraction (LC 592)",
        ],
    ),
    Topic(
        slug="sieve",
        name="Sieve and smallest prime factor",
        family="Number theory / primes",
        module="Number_Theory.sieve",
        entry="primes_up_to",
        mental_model=(
            "Instead of testing each number for primality, let each prime cross out its "
            "multiples. Recording the first prime that crosses out a number gives its "
            "smallest prime factor, and repeated division by it factorises in O(log x)."
        ),
        invariant="When p is reached with is_prime[p] still set, p is prime and all composites below p*p are already crossed out.",
        complexity=C("O(n log log n)", "O(n log log n)", "O(n log log n)", "O(n)"),
        use_when=(
            "Many primality checks or factorisations up to about 10^7: count primes, "
            "distinct prime factors, divisor counts, coprime pairs."
        ),
        avoid_when="Only one number to test, or numbers up to 10^12: trial division to sqrt(x).",
        pitfalls=[
            "Start crossing out at p*p, not 2*p, and stop the outer loop at sqrt(n).",
            "0 and 1 are not prime.",
            "Lists of 10^7 Python ints use hundreds of MB; a bytearray uses 10 MB.",
        ],
        see_also=["extended_gcd", "mod_pow_binomial"],
        interview=[
            "Count Primes (LC 204)",
            "Closest Prime Numbers in Range (LC 2523)",
            "Largest Component Size by Common Factor (LC 952)",
        ],
    ),
    Topic(
        slug="mod_pow_binomial",
        name="Fast power and nCr mod p",
        family="Number theory / modular arithmetic",
        module="Number_Theory.modular",
        entry="Binomial",
        mental_model=(
            "Exponentiation by squaring reads the exponent in binary: square once per "
            "bit, multiply in when the bit is set. Combined with Fermat (a^(p-2) is a's "
            "inverse mod prime p), precomputed factorials make every nCr an O(1) lookup."
        ),
        invariant="fact[i] = i! mod p and inv_fact[i] * fact[i] = 1 mod p for every i <= max_n.",
        complexity=C("O(log e) power", "O(n) setup", "O(1) per nCr", "O(n)"),
        use_when=(
            "Counting answers 'modulo 10^9 + 7': lattice paths, arrangements with "
            "repeats, stars and bars, any formula with factorials or large powers."
        ),
        avoid_when="The modulus is not prime (use Lucas or extended GCD inverses), or n >= p.",
        pitfalls=[
            "Reduce after every multiplication; in C++/Java the product of two values "
            "below 10^9 + 7 needs 64-bit integers.",
            "Division does not survive mod: multiply by the modular inverse instead.",
            "Build inv_fact from the top down with one pow call, not one pow per entry.",
        ],
        see_also=["extended_gcd", "sieve"],
        interview=[
            "Pow(x, n) (LC 50)",
            "Unique Paths (LC 62) with large grids",
            "Count Sorted Vowel Strings (LC 1641)",
            "Number of Ways to Reach a Position After Exactly k Steps (LC 2400)",
        ],
    ),
    Topic(
        slug="bit_tricks",
        name="Bit manipulation tricks",
        family="Bit manipulation / tricks",
        module="Bit_Manipulation.bit_tricks",
        entry="popcount",
        mental_model=(
            "An integer is a set of bit positions. x & (x - 1) removes the lowest member, "
            "x & -x isolates it, XOR toggles and cancels pairs, and (sub - 1) & mask "
            "walks every subset of a set."
        ),
        invariant="Each loop iteration of popcount removes exactly one set bit.",
        complexity=C("O(1)", "O(set bits)", "O(bits)", "O(1)"),
        use_when=(
            "Subsets of small sets, parity and pairing problems (single number), powers "
            "of two, Gray codes, Fenwick-tree index arithmetic."
        ),
        avoid_when="Readability matters more than a constant factor and a set or Counter is clear.",
        pitfalls=[
            "Python ints are unbounded: ~x is -x - 1, and right-shifting a negative never "
            "reaches 0. Mask to a width (x & 0xFFFFFFFF) when emulating 32-bit code.",
            "Operator precedence: x & 1 == 0 parses as x & (1 == 0); write (x & 1) == 0.",
            "Iterating submasks must include 0 and stop after it, or it loops forever.",
        ],
        see_also=["bitmask_tsp", "fenwick_tree"],
        interview=[
            "Single Number (LC 136)",
            "Counting Bits (LC 338)",
            "Gray Code (LC 89)",
            "Subsets (LC 78) with masks",
        ],
    ),
]
