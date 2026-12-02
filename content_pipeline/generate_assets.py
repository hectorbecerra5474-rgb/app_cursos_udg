#!/usr/bin/env python3
"""Genera modulos_curso.json y las 5 lecciones HTML interactivas desde curso_espacios_vectoriales.json."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
COURSE_GRAPH_PATH = Path(__file__).resolve().parent / "curso_espacios_vectoriales.json"
SEEDER_OUTPUT_PATH = ROOT_DIR / "backend" / "src" / "seeders" / "data" / "modulos_curso.json"
LESSONS_DIR = ROOT_DIR / "cursos_app" / "assets" / "lessons"


def load_extracted_graph() -> dict[str, dict[str, Any]]:
    """Carga el grafo topologico extraido de Mathlib4 indexado por nombre."""
    if not COURSE_GRAPH_PATH.exists():
        return {}
    with COURSE_GRAPH_PATH.open("r", encoding="utf-8") as fh:
        items = json.load(fh)
    return {item["nombre"]: item for item in items if isinstance(item, dict) and "nombre" in item}


MODULES_CATALOG: list[dict[str, Any]] = [
    {
        "orden": 1,
        "clave_raiz": "Module",
        "asset_html": "modulo_1.html",
        "traducciones": {
            "es": {
                "titulo": "Módulo 1: Axiomas y Estructura de Espacio Vectorial",
                "descripcion": "Fundamentos algebraicos de un módulo sobre un semianillo y su especialización a espacios vectoriales en Mathlib4.",
            },
            "en": {
                "titulo": "Module 1: Vector Space Axioms and Structure",
                "descripcion": "Algebraic foundations of a module over a semiring and its specialization to vector spaces in Mathlib4.",
            },
            "pt": {
                "titulo": "Módulo 1: Axiomas e Estrutura de Espaço Vetorial",
                "descripcion": "Fundamentos algébricos de um módulo sobre um semianel e sua especialização para espaços vetoriais no Mathlib4.",
            },
        },
        "objetos": [
            {
                "nombre": "Module",
                "nivel": 0,
                "tipo": "class",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "class Module (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] extends DistribMulAction R M where add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x; zero_smul : ∀ x : M, (0 : R) • x = 0",
                "formula_latex": r"(r + s) \cdot x = r \cdot x + s \cdot x, \quad 0 \cdot x = 0",
                "dependencias_previas": [],
                "traducciones": {
                    "es": {
                        "titulo": "Clase Module (Espacio Vectorial)",
                        "explicacion": "Define un espacio vectorial cuando el anillo de escalares R es un cuerpo. Extiende la acción distributiva añadiendo distributividad de la suma escalar y anulación por cero.",
                    },
                    "en": {
                        "titulo": "Module Class (Vector Space)",
                        "explicacion": "Defines a vector space when the scalar ring R is a field. Extends distributive scalar action with scalar-addition distributivity and zero annihilation.",
                    },
                    "pt": {
                        "titulo": "Classe Module (Espaço Vetorial)",
                        "explicacion": "Define um espaço vetorial quando o anel de escalares R é um corpo. Estende a ação distributiva com distributividade da soma escalar e anulação por zero.",
                    },
                },
            },
            {
                "nombre": "Module.add_smul",
                "nivel": 1,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem Module.add_smul {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r s : R) (x : M) : (r + s) • x = r • x + s • x",
                "formula_latex": r"(r + s) \cdot x = r \cdot x + s \cdot x",
                "dependencias_previas": ["Module"],
                "traducciones": {
                    "es": {
                        "titulo": "Distributividad en Escalares",
                        "explicacion": "Establece que multiplicar un vector por la suma de dos escalares equivale a sumar los productos individuales.",
                    },
                    "en": {
                        "titulo": "Scalar Addition Distributivity",
                        "explicacion": "States that scaling a vector by a sum of two scalars equals the sum of the individual scaled vectors.",
                    },
                    "pt": {
                        "titulo": "Distributividade nos Escalares",
                        "explicacion": "Estabelece que multiplicar um vetor pela soma de dois escalares equivale à soma dos produtos individuais.",
                    },
                },
            },
            {
                "nombre": "Module.zero_smul",
                "nivel": 1,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem Module.zero_smul {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (x : M) : (0 : R) • x = 0",
                "formula_latex": r"0_R \cdot x = 0_M",
                "dependencias_previas": ["Module"],
                "traducciones": {
                    "es": {
                        "titulo": "Anulación por Escalar Cero",
                        "explicacion": "Todo vector multiplicado por el escalar cero produce el vector nulo del espacio.",
                    },
                    "en": {
                        "titulo": "Zero Scalar Annihilation",
                        "explicacion": "Any vector multiplied by the zero scalar yields the zero vector of the space.",
                    },
                    "pt": {
                        "titulo": "Anulação pelo Escalar Zero",
                        "explicacion": "Todo vetor multiplicado pelo escalar zero produz o vetor nulo do espaço.",
                    },
                },
            },
            {
                "nombre": "smul_add",
                "nivel": 1,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem smul_add {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r : R) (x y : M) : r • (x + y) = r • x + r • y",
                "formula_latex": r"r \cdot (x + y) = r \cdot x + r \cdot y",
                "dependencias_previas": ["Module"],
                "traducciones": {
                    "es": {
                        "titulo": "Distributividad en Vectores",
                        "explicacion": "La multiplicación escalar se distribuye sobre la suma de dos vectores.",
                    },
                    "en": {
                        "titulo": "Vector Addition Distributivity",
                        "explicacion": "Scalar multiplication distributes over the sum of two vectors.",
                    },
                    "pt": {
                        "titulo": "Distributividade nos Vetores",
                        "explicacion": "A multiplicação escalar distribui-se sobre a soma de dois vetores.",
                    },
                },
            },
            {
                "nombre": "smul_zero",
                "nivel": 1,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem smul_zero {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r : R) : r • (0 : M) = 0",
                "formula_latex": r"r \cdot 0_M = 0_M",
                "dependencias_previas": ["Module"],
                "traducciones": {
                    "es": {
                        "titulo": "Invariancia del Vector Cero",
                        "explicacion": "Escalar el vector nulo con cualquier escalar r siempre devuelve el vector nulo.",
                    },
                    "en": {
                        "titulo": "Zero Vector Invariance",
                        "explicacion": "Scaling the zero vector by any scalar r always returns the zero vector.",
                    },
                    "pt": {
                        "titulo": "Invariância do Vetor Zero",
                        "explicacion": "Escalar o vetor nulo por qualquer escalar r sempre retorna o vetor nulo.",
                    },
                },
            },
            {
                "nombre": "neg_smul",
                "nivel": 2,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem neg_smul {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (r : R) (x : M) : (-r) • x = -(r • x)",
                "formula_latex": r"(-r) \cdot x = -(r \cdot x)",
                "dependencias_previas": ["Module", "Module.add_smul", "Module.zero_smul"],
                "traducciones": {
                    "es": {
                        "titulo": "Inverso Aditivo Escalar",
                        "explicacion": "Demuestra que el opuesto del escalar produce el vector opuesto, combinando distributividad y anulación por cero.",
                    },
                    "en": {
                        "titulo": "Scalar Additive Inverse",
                        "explicacion": "Proves that negating the scalar negates the scaled vector by combining distributivity and zero annihilation.",
                    },
                    "pt": {
                        "titulo": "Inverso Aditivo Escalar",
                        "explicacion": "Demonstra que o oposto do escalar produz o vetor oposto, combinando distributividade e anulação por zero.",
                    },
                },
            },
            {
                "nombre": "map_inv_natCast_smul",
                "nivel": 2,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem map_inv_natCast_smul [AddCommMonoid M] [AddCommMonoid M₂] {F : Type*} [FunLike F M M₂] [AddMonoidHomClass F M M₂] (f : F) (R S : Type*) [DivisionSemiring R] [DivisionSemiring S] [Module R M] [Module S M₂] (n : ℕ) (x : M) : f ((n⁻¹ : R) • x) = (n⁻¹ : S) • f x",
                "formula_latex": r"f(n^{-1} \cdot x) = n^{-1} \cdot f(x)",
                "dependencias_previas": ["Module"],
                "traducciones": {
                    "es": {
                        "titulo": "Preservación de Escalares Inversos Naturales",
                        "explicacion": "Todo homomorfismo aditivo entre espacios sobre cuerpos preserva automáticamente la acción de recíprocos naturales n⁻¹.",
                    },
                    "en": {
                        "titulo": "Preservation of Natural Inverse Scalars",
                        "explicacion": "Every additive homomorphism between spaces over division semirings automatically preserves natural reciprocal scaling n⁻¹.",
                    },
                    "pt": {
                        "titulo": "Preservação de Escalares Inversos Naturais",
                        "explicacion": "Todo homomorfismo aditivo entre espaços sobre corpos preserva automaticamente a ação de inversos naturais n⁻¹.",
                    },
                },
            },
            {
                "nombre": "map_rat_smul",
                "nivel": 3,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
                "enunciado_formal": "theorem map_rat_smul [AddCommGroup M] [AddCommGroup M₂] [_instM : Module ℚ M] [_instM₂ : Module ℚ M₂] {F : Type*} [FunLike F M M₂] [AddMonoidHomClass F M M₂] (f : F) (c : ℚ) (x : M) : f (c • x) = c • f x",
                "formula_latex": r"f(c \cdot x) = c \cdot f(x), \quad \forall c \in \mathbb{Q}",
                "dependencias_previas": ["Module", "map_inv_natCast_smul"],
                "traducciones": {
                    "es": {
                        "titulo": "Q-Linealidad Automática",
                        "explicacion": "Cualquier función aditiva entre espacios vectoriales sobre los racionales ℚ es automáticamente ℚ-lineal.",
                    },
                    "en": {
                        "titulo": "Automatic Q-Linearity",
                        "explicacion": "Any additive map between rational vector spaces is automatically ℚ-linear.",
                    },
                    "pt": {
                        "titulo": "Q-Linearidade Automática",
                        "explicacion": "Qualquer função aditiva entre espaços vetoriais sobre os racionais ℚ é automaticamente ℚ-linear.",
                    },
                },
            },
        ],
        "mini_reto": {
            "pregunta": {
                "es": "¿Qué par de axiomas distingue a `Module` sobre `DistribMulAction` en Mathlib4?",
                "en": "Which pair of axioms distinguishes `Module` over `DistribMulAction` in Mathlib4?",
                "pt": "Qual par de axiomas distingue `Module` de `DistribMulAction` no Mathlib4?",
            },
            "opciones": {
                "es": [
                    "add_smul y zero_smul",
                    "smul_add y smul_zero",
                    "mul_smul y one_smul",
                ],
                "en": [
                    "add_smul and zero_smul",
                    "smul_add and smul_zero",
                    "mul_smul and one_smul",
                ],
                "pt": [
                    "add_smul e zero_smul",
                    "smul_add e smul_zero",
                    "mul_smul e one_smul",
                ],
            },
            "indice_correcto": 0,
            "explicacion": {
                "es": "`DistribMulAction` ya incluye `smul_add` y `smul_zero`; `Module` añade `add_smul` y `zero_smul`.",
                "en": "`DistribMulAction` already includes `smul_add` and `smul_zero`; `Module` adds `add_smul` and `zero_smul`.",
                "pt": "`DistribMulAction` já inclui `smul_add` e `smul_zero`; `Module` adiciona `add_smul` e `zero_smul`.",
            },
        },
        "preguntas_json": [
            {
                "id": 1,
                "pregunta": {
                    "es": "En Mathlib4, ¿qué estructura algebraica extiende directamente la clase `Module R M`?",
                    "en": "In Mathlib4, which algebraic typeclass does `Module R M` directly extend?",
                    "pt": "No Mathlib4, qual classe algébrica `Module R M` estende diretamente?",
                },
                "opciones": {
                    "es": ["DistribMulAction R M", "RingHom R M", "LinearEquiv R M", "AddSubmonoid M"],
                    "en": ["DistribMulAction R M", "RingHom R M", "LinearEquiv R M", "AddSubmonoid M"],
                    "pt": ["DistribMulAction R M", "RingHom R M", "LinearEquiv R M", "AddSubmonoid M"],
                },
                "indice_correcto": 0,
            },
            {
                "id": 2,
                "pregunta": {
                    "es": "¿Qué afirma el teorema `neg_smul` en un módulo sobre un anillo?",
                    "en": "What does the theorem `neg_smul` state for a module over a ring?",
                    "pt": "O que afirma o teorema `neg_smul` em um módulo sobre um anel?",
                },
                "opciones": {
                    "es": ["(-r) • x = -(r • x)", "r • (-x) = r • x", "(-r) • (-x) = 0", "-(r + s) • x = x"],
                    "en": ["(-r) • x = -(r • x)", "r • (-x) = r • x", "(-r) • (-x) = 0", "-(r + s) • x = x"],
                    "pt": ["(-r) • x = -(r • x)", "r • (-x) = r • x", "(-r) • (-x) = 0", "-(r + s) • x = x"],
                },
                "indice_correcto": 0,
            },
            {
                "id": 3,
                "pregunta": {
                    "es": "Según `map_rat_smul`, ¿qué propiedad basta para que `f : M →+ M₂` preserve escalares en `ℚ`?",
                    "en": "According to `map_rat_smul`, which property suffices for `f : M →+ M₂` to preserve `ℚ`-scalars?",
                    "pt": "Segundo `map_rat_smul`, qual propriedade basta para que `f : M →+ M₂` preserve escalares em `ℚ`?",
                },
                "opciones": {
                    "es": [
                        "Ser un homomorfismo aditivo (`AddMonoidHomClass`)",
                        "Ser una biyección continua",
                        "Preservar el producto interno",
                        "Tener dominio finito",
                    ],
                    "en": [
                        "Being an additive homomorphism (`AddMonoidHomClass`)",
                        "Being a continuous bijection",
                        "Preserving an inner product",
                        "Having a finite domain",
                    ],
                    "pt": [
                        "Ser um homomorfismo aditivo (`AddMonoidHomClass`)",
                        "Ser uma bijeção contínua",
                        "Preservar o produto interno",
                        "Ter domínio finito",
                    ],
                },
                "indice_correcto": 0,
            },
        ],
    },
    {
        "orden": 2,
        "clave_raiz": "Submodule",
        "asset_html": "modulo_2.html",
        "traducciones": {
            "es": {
                "titulo": "Módulo 2: Subespacios Vectoriales",
                "descripcion": "Subconjuntos cerrados bajo suma y multiplicación escalar, núcleo lineal y complementos directos.",
            },
            "en": {
                "titulo": "Module 2: Vector Subspaces",
                "descripcion": "Subsets closed under addition and scalar multiplication, linear kernels, and direct complements.",
            },
            "pt": {
                "titulo": "Módulo 2: Subespaços Vetoriais",
                "descripcion": "Subconjuntos fechados sob soma e multiplicação escalar, núcleo linear e complementos diretos.",
            },
        },
        "objetos": [
            {
                "nombre": "Submodule",
                "nivel": 1,
                "tipo": "structure",
                "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
                "enunciado_formal": "structure Submodule (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] [Module R M] extends AddSubmonoid M, SubMulAction R M",
                "formula_latex": r"W \le V \iff 0 \in W \land (\forall x,y \in W,\, x+y \in W) \land (\forall r \in R,\, x \in W \Rightarrow r\cdot x \in W)",
                "dependencias_previas": ["Module"],
                "traducciones": {
                    "es": {
                        "titulo": "Estructura Submodule",
                        "explicacion": "Modela un subespacio vectorial combinando submonoide aditivo y cerradura bajo la acción escalar.",
                    },
                    "en": {
                        "titulo": "Submodule Structure",
                        "explicacion": "Models a vector subspace by combining an additive submonoid with closure under scalar action.",
                    },
                    "pt": {
                        "titulo": "Estrutura Submodule",
                        "explicacion": "Modela um subespaço vetorial combinando submonoide aditivo e fechamento sob ação escalar.",
                    },
                },
            },
            {
                "nombre": "Submodule.zero_mem",
                "nivel": 2,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
                "enunciado_formal": "theorem Submodule.zero_mem {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (p : Submodule R M) : (0 : M) ∈ p",
                "formula_latex": r"0 \in p",
                "dependencias_previas": ["Submodule"],
                "traducciones": {
                    "es": {
                        "titulo": "Pertenencia del Vector Cero",
                        "explicacion": "Todo subespacio vectorial contiene necesariamente al elemento neutro aditivo.",
                    },
                    "en": {
                        "titulo": "Zero Membership",
                        "explicacion": "Every vector subspace necessarily contains the additive identity element.",
                    },
                    "pt": {
                        "titulo": "Pertinência do Vetor Zero",
                        "explicacion": "Todo subespaço vetorial contém necessariamente o elemento neutro aditivo.",
                    },
                },
            },
            {
                "nombre": "Submodule.add_mem",
                "nivel": 2,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
                "enunciado_formal": "theorem Submodule.add_mem {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (p : Submodule R M) {x y : M} (hx : x ∈ p) (hy : y ∈ p) : x + y ∈ p",
                "formula_latex": r"x \in p \land y \in p \implies x + y \in p",
                "dependencias_previas": ["Submodule"],
                "traducciones": {
                    "es": {
                        "titulo": "Cerradura bajo Suma",
                        "explicacion": "Si dos vectores pertenecen al subespacio p, su suma también permanece en p.",
                    },
                    "en": {
                        "titulo": "Closure under Addition",
                        "explicacion": "If two vectors belong to subspace p, their sum also remains in p.",
                    },
                    "pt": {
                        "titulo": "Fechamento sob Soma",
                        "explicacion": "Se dois vetores pertencem ao subespaço p, sua soma também permanece em p.",
                    },
                },
            },
            {
                "nombre": "Submodule.smul_mem",
                "nivel": 2,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
                "enunciado_formal": "theorem Submodule.smul_mem {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (p : Submodule R M) (r : R) {x : M} (hx : x ∈ p) : r • x ∈ p",
                "formula_latex": r"x \in p \implies r \cdot x \in p",
                "dependencias_previas": ["Submodule"],
                "traducciones": {
                    "es": {
                        "titulo": "Cerradura Escalar",
                        "explicacion": "Escalar cualquier vector del subespacio p por un elemento r ∈ R mantiene el resultado dentro de p.",
                    },
                    "en": {
                        "titulo": "Scalar Closure",
                        "explicacion": "Scaling any vector in subspace p by r ∈ R keeps the result inside p.",
                    },
                    "pt": {
                        "titulo": "Fechamento Escalar",
                        "explicacion": "Escalar qualquer vetor do subespaço p por r ∈ R mantém o resultado dentro de p.",
                    },
                },
            },
            {
                "nombre": "Submodule.neg_mem",
                "nivel": 3,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
                "enunciado_formal": "theorem Submodule.neg_mem {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (p : Submodule R M) {x : M} (hx : x ∈ p) : -x ∈ p",
                "formula_latex": r"x \in p \implies -x \in p",
                "dependencias_previas": ["Submodule.smul_mem", "neg_smul"],
                "traducciones": {
                    "es": {
                        "titulo": "Cerradura bajo Inversos",
                        "explicacion": "Se deduce multiplicando por el escalar -1, garantizando que todo subespacio sobre un anillo sea subgrupo.",
                    },
                    "en": {
                        "titulo": "Closure under Negation",
                        "explicacion": "Follows by scaling with -1, ensuring every submodule over a ring is an additive subgroup.",
                    },
                    "pt": {
                        "titulo": "Fechamento sob Opostos",
                        "explicacion": "Deduz-se multiplicando pelo escalar -1, garantindo que todo submódulo sobre um anel seja subgrupo.",
                    },
                },
            },
            {
                "nombre": "LinearMap.ker",
                "nivel": 3,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
                "enunciado_formal": "def LinearMap.ker (f : M →ₗ[R] M₂) : Submodule R M := Submodule.comap f ⊥",
                "formula_latex": r"\ker(f) = \{x \in M \mid f(x) = 0\}",
                "dependencias_previas": ["Submodule", "Submodule.zero_mem"],
                "traducciones": {
                    "es": {
                        "titulo": "Núcleo de un Mapa Lineal",
                        "explicacion": "Subespacio del dominio formado por todos los vectores cuya imagen bajo f es el vector cero.",
                    },
                    "en": {
                        "titulo": "Kernel of a Linear Map",
                        "explicacion": "Subspace of the domain consisting of all vectors mapped to zero by f.",
                    },
                    "pt": {
                        "titulo": "Núcleo de um Mapa Linear",
                        "explicacion": "Subespaço do domínio formado por todos os vetores cuja imagem sob f é o vetor zero.",
                    },
                },
            },
            {
                "nombre": "Submodule.exists_isCompl",
                "nivel": 3,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "theorem Submodule.exists_isCompl (p : Submodule K V) : ∃ q : Submodule K V, IsCompl p q",
                "formula_latex": r"\forall p \le V,\; \exists q \le V : p \cap q = \{0\} \land p + q = V",
                "dependencias_previas": ["Submodule"],
                "traducciones": {
                    "es": {
                        "titulo": "Existencia de Subespacio Complementario",
                        "explicacion": "En todo espacio vectorial sobre un cuerpo K, cada subespacio p posee un complemento directo q.",
                    },
                    "en": {
                        "titulo": "Existence of Complementary Subspace",
                        "explicacion": "In every vector space over a division ring K, every subspace p admits a direct complement q.",
                    },
                    "pt": {
                        "titulo": "Existência de Subespaço Complementar",
                        "explicacion": "Em todo espaço vetorial sobre um corpo K, cada subespaço p possui um complemento direto q.",
                    },
                },
            },
            {
                "nombre": "Submodule.exists_le_ker_of_lt_top",
                "nivel": 4,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "theorem Submodule.exists_le_ker_of_lt_top (p : Submodule K V) (hp : p < ⊤) : ∃ (f : V →ₗ[K] K), f ≠ 0 ∧ p ≤ ker f",
                "formula_latex": r"p < V \implies \exists f \in V^* \setminus \{0\},\; p \subseteq \ker(f)",
                "dependencias_previas": ["Submodule", "LinearMap.ker", "Submodule.exists_isCompl"],
                "traducciones": {
                    "es": {
                        "titulo": "Separación por Funcionales Lineales",
                        "explicacion": "Todo subespacio propio p queda contenido en el núcleo de algún funcional lineal no nulo hacia el cuerpo K.",
                    },
                    "en": {
                        "titulo": "Separation by Linear Functionals",
                        "explicacion": "Any proper subspace p is contained in the kernel of some nonzero linear functional into K.",
                    },
                    "pt": {
                        "titulo": "Separação por Funcionais Lineares",
                        "explicacion": "Todo subespaço próprio p está contido no núcleo de algum funcional linear não nulo em K.",
                    },
                },
            },
        ],
        "mini_reto": {
            "pregunta": {
                "es": "¿Qué condición garantiza que `LinearMap.ker f` sea siempre no vacío?",
                "en": "Which condition guarantees `LinearMap.ker f` is always non-empty?",
                "pt": "Qual condição garante que `LinearMap.ker f` seja sempre não vazio?",
            },
            "opciones": {
                "es": [
                    "Submodule.zero_mem (0 ∈ ker f)",
                    "Submodule.exists_isCompl",
                    "Submodule.neg_mem",
                ],
                "en": [
                    "Submodule.zero_mem (0 ∈ ker f)",
                    "Submodule.exists_isCompl",
                    "Submodule.neg_mem",
                ],
                "pt": [
                    "Submodule.zero_mem (0 ∈ ker f)",
                    "Submodule.exists_isCompl",
                    "Submodule.neg_mem",
                ],
            },
            "indice_correcto": 0,
            "explicacion": {
                "es": "Todo subespacio contiene al 0 (`Submodule.zero_mem`), y toda aplicación lineal envía 0 en 0.",
                "en": "Every subspace contains 0 (`Submodule.zero_mem`), and every linear map sends 0 to 0.",
                "pt": "Todo subespaço contém o 0 (`Submodule.zero_mem`), e todo mapa linear envia 0 em 0.",
            },
        },
        "preguntas_json": [
            {
                "id": 1,
                "pregunta": {
                    "es": "¿Qué dos estructuras extiende `Submodule R M` en Lean 4?",
                    "en": "Which two structures does `Submodule R M` extend in Lean 4?",
                    "pt": "Quais duas estruturas `Submodule R M` estende no Lean 4?",
                },
                "opciones": {
                    "es": [
                        "AddSubmonoid M y SubMulAction R M",
                        "Group M y Field R",
                        "Basis ι R M y LinearMap",
                        "Finsupp y Set M",
                    ],
                    "en": [
                        "AddSubmonoid M and SubMulAction R M",
                        "Group M and Field R",
                        "Basis ι R M and LinearMap",
                        "Finsupp and Set M",
                    ],
                    "pt": [
                        "AddSubmonoid M e SubMulAction R M",
                        "Group M e Field R",
                        "Basis ι R M e LinearMap",
                        "Finsupp e Set M",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 2,
                "pregunta": {
                    "es": "¿Cómo se define formalmente `LinearMap.ker f` en Mathlib4?",
                    "en": "How is `LinearMap.ker f` formally defined in Mathlib4?",
                    "pt": "Como é definido formalmente `LinearMap.ker f` no Mathlib4?",
                },
                "opciones": {
                    "es": [
                        "Submodule.comap f ⊥",
                        "Submodule.map f ⊤",
                        "Submodule.span R {0}",
                        "IsCompl f ⊤",
                    ],
                    "en": [
                        "Submodule.comap f ⊥",
                        "Submodule.map f ⊤",
                        "Submodule.span R {0}",
                        "IsCompl f ⊤",
                    ],
                    "pt": [
                        "Submodule.comap f ⊥",
                        "Submodule.map f ⊤",
                        "Submodule.span R {0}",
                        "IsCompl f ⊤",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 3,
                "pregunta": {
                    "es": "¿Qué asegura el teorema `Submodule.exists_isCompl` para un espacio vectorial?",
                    "en": "What does `Submodule.exists_isCompl` guarantee for a vector space?",
                    "pt": "O que garante o teorema `Submodule.exists_isCompl` para um espaço vetorial?",
                },
                "opciones": {
                    "es": [
                        "Todo subespacio tiene un complemento directo q",
                        "Todo subespacio tiene dimensión 1",
                        "Todo funcional lineal es inyectivo",
                        "La intersección de subespacios es vacía",
                    ],
                    "en": [
                        "Every subspace has a direct complement q",
                        "Every subspace has dimension 1",
                        "Every linear functional is injective",
                        "The intersection of subspaces is empty",
                    ],
                    "pt": [
                        "Todo subespaço possui um complemento direto q",
                        "Todo subespaço tem dimensão 1",
                        "Todo funcional linear é injetivo",
                        "A interseção de subespaços é vazia",
                    ],
                },
                "indice_correcto": 0,
            },
        ],
    },
    {
        "orden": 3,
        "clave_raiz": "Submodule.span",
        "asset_html": "modulo_3.html",
        "traducciones": {
            "es": {
                "titulo": "Módulo 3: Combinaciones Lineales y Generadores",
                "descripcion": "Construcción del menor subespacio generado por un conjunto y el operador de combinación lineal finita.",
            },
            "en": {
                "titulo": "Module 3: Linear Combinations and Span",
                "descripcion": "Construction of the smallest subspace generated by a set and the finite linear combination map.",
            },
            "pt": {
                "titulo": "Módulo 3: Combinações Lineares e Geradores",
                "descripcion": "Construção do menor subespaço gerado por um conjunto e o operador de combinação linear finita.",
            },
        },
        "objetos": [
            {
                "nombre": "Submodule.span",
                "nivel": 2,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
                "enunciado_formal": "def Submodule.span (R : Type u) {M : Type v} [Semiring R] [AddCommMonoid M] [Module R M] (s : Set M) : Submodule R M := sInf { p | s ⊆ p }",
                "formula_latex": r"\operatorname{span}_R(S) = \bigcap \{p \le M \mid S \subseteq p\}",
                "dependencias_previas": ["Submodule"],
                "traducciones": {
                    "es": {
                        "titulo": "Subespacio Generado (Span)",
                        "explicacion": "Es el ínfimo (intersección) de todos los subespacios que contienen al conjunto s.",
                    },
                    "en": {
                        "titulo": "Linear Span",
                        "explicacion": "Defined as the infimum (intersection) of all subspaces containing the set s.",
                    },
                    "pt": {
                        "titulo": "Subespaço Gerado (Span)",
                        "explicacion": "É o ínfimo (interseção) de todos os subespaços que contêm o conjunto s.",
                    },
                },
            },
            {
                "nombre": "Submodule.subset_span",
                "nivel": 3,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
                "enunciado_formal": "theorem Submodule.subset_span {s : Set M} : s ⊆ Submodule.span R s",
                "formula_latex": r"S \subseteq \operatorname{span}_R(S)",
                "dependencias_previas": ["Submodule.span"],
                "traducciones": {
                    "es": {
                        "titulo": "Inclusión de Generadores",
                        "explicacion": "Todo elemento del conjunto generador pertenece al subespacio que genera.",
                    },
                    "en": {
                        "titulo": "Generator Inclusion",
                        "explicacion": "Every element of the generating set belongs to its span.",
                    },
                    "pt": {
                        "titulo": "Inclusão dos Geradores",
                        "explicacion": "Todo elemento do conjunto gerador pertence ao subespaço que ele gera.",
                    },
                },
            },
            {
                "nombre": "Submodule.span_le",
                "nivel": 3,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
                "enunciado_formal": "theorem Submodule.span_le {s : Set M} {p : Submodule R M} : Submodule.span R s ≤ p ↔ s ⊆ p",
                "formula_latex": r"\operatorname{span}_R(S) \le p \iff S \subseteq p",
                "dependencias_previas": ["Submodule.span"],
                "traducciones": {
                    "es": {
                        "titulo": "Propiedad Universal del Generado",
                        "explicacion": "Caracteriza a span como el menor subespacio que contiene a s (inserción de Galois).",
                    },
                    "en": {
                        "titulo": "Universal Property of Span",
                        "explicacion": "Characterizes span as the least subspace containing s (Galois insertion).",
                    },
                    "pt": {
                        "titulo": "Propriedade Universal do Gerado",
                        "explicacion": "Caracteriza o span como o menor subespaço que contém s (inserção de Galois).",
                    },
                },
            },
            {
                "nombre": "Submodule.span_mono",
                "nivel": 4,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
                "enunciado_formal": "theorem Submodule.span_mono {s t : Set M} (h : s ⊆ t) : Submodule.span R s ≤ Submodule.span R t",
                "formula_latex": r"S \subseteq T \implies \operatorname{span}_R(S) \le \operatorname{span}_R(T)",
                "dependencias_previas": ["Submodule.subset_span", "Submodule.span_le"],
                "traducciones": {
                    "es": {
                        "titulo": "Monotonía del Generado",
                        "explicacion": "Agregar más vectores generadores nunca reduce el subespacio generado.",
                    },
                    "en": {
                        "titulo": "Monotonicity of Span",
                        "explicacion": "Adding more generating vectors never shrinks the generated subspace.",
                    },
                    "pt": {
                        "titulo": "Monotonicidade do Gerado",
                        "explicacion": "Adicionar mais vetores geradores nunca reduz o subespaço gerado.",
                    },
                },
            },
            {
                "nombre": "Submodule.span_eq",
                "nivel": 4,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
                "enunciado_formal": "theorem Submodule.span_eq (p : Submodule R M) : Submodule.span R (p : Set M) = p",
                "formula_latex": r"\operatorname{span}_R(p) = p",
                "dependencias_previas": ["Submodule.subset_span", "Submodule.span_le"],
                "traducciones": {
                    "es": {
                        "titulo": "Idempotencia sobre Subespacios",
                        "explicacion": "El subespacio generado por todos los vectores de un subespacio p coincide con p.",
                    },
                    "en": {
                        "titulo": "Idempotence on Subspaces",
                        "explicacion": "The span of an existing subspace p is equal to p itself.",
                    },
                    "pt": {
                        "titulo": "Idempotência sobre Subespaços",
                        "explicacion": "O subespaço gerado por todos os vetores de um subespaço p coincide com p.",
                    },
                },
            },
            {
                "nombre": "Finsupp.linearCombination",
                "nivel": 3,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
                "enunciado_formal": "def Finsupp.linearCombination (R : Type*) {M ι : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (v : ι → M) : (ι →₀ R) →ₗ[R] M",
                "formula_latex": r"\Phi_v(c) = \sum_{i \in \operatorname{supp}(c)} c_i \cdot v_i",
                "dependencias_previas": ["Module", "Submodule.add_mem", "Submodule.smul_mem"],
                "traducciones": {
                    "es": {
                        "titulo": "Combinación Lineal Finita",
                        "explicacion": "Mapa lineal que evalúa combinaciones lineales de coeficientes con soporte finito sobre la familia v.",
                    },
                    "en": {
                        "titulo": "Finite Linear Combination",
                        "explicacion": "Linear map evaluating finitely supported scalar coefficients against the family v.",
                    },
                    "pt": {
                        "titulo": "Combinação Linear Finita",
                        "explicacion": "Mapa linear que avalia combinações lineares de coeficientes com suporte finito sobre a família v.",
                    },
                },
            },
            {
                "nombre": "Submodule.mem_span_insert",
                "nivel": 4,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Span/Basic.lean",
                "enunciado_formal": "theorem Submodule.mem_span_insert {s : Set M} {x y : M} : x ∈ Submodule.span R (insert y s) ↔ ∃ a : R, ∃ z ∈ Submodule.span R s, x = a • y + z",
                "formula_latex": r"x \in \operatorname{span}(S \cup \{y\}) \iff \exists a \in R,\, \exists z \in \operatorname{span}(S) : x = a y + z",
                "dependencias_previas": ["Submodule.span", "Submodule.add_mem", "Submodule.smul_mem", "Submodule.subset_span"],
                "traducciones": {
                    "es": {
                        "titulo": "Pertenencia al Insertar un Vector",
                        "explicacion": "Descompone cualquier vector de span(insert y s) como múltiplo de y más un vector en span(s).",
                    },
                    "en": {
                        "titulo": "Membership on Vector Insertion",
                        "explicacion": "Decomposes any vector in span(insert y s) into a scalar multiple of y plus a vector in span(s).",
                    },
                    "pt": {
                        "titulo": "Pertinência ao Inserir um Vetor",
                        "explicacion": "Decompõe qualquer vetor de span(insert y s) como múltiplo de y mais um vetor em span(s).",
                    },
                },
            },
            {
                "nombre": "nonzero_span_atom",
                "nivel": 4,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "theorem nonzero_span_atom (v : V) (hv : v ≠ 0) : IsAtom (span K {v} : Submodule K V)",
                "formula_latex": r"v \neq 0 \implies \operatorname{span}_K\{v\} \text{ es un átomo en } \mathcal{L}(V)",
                "dependencias_previas": ["Submodule.span", "Submodule.span_le"],
                "traducciones": {
                    "es": {
                        "titulo": "Recta Generada como Átomo",
                        "explicacion": "La recta generada por un vector no nulo es minimal entre los subespacios no triviales (átomo del retículo).",
                    },
                    "en": {
                        "titulo": "Span of Nonzero Vector is an Atom",
                        "explicacion": "The line spanned by a nonzero vector is minimal among nontrivial subspaces in the lattice.",
                    },
                    "pt": {
                        "titulo": "Reta Gerada como Átomo",
                        "explicacion": "A reta gerada por um vetor não nulo é minimal entre os subespaços não triviais (átomo do reticulado).",
                    },
                },
            },
        ],
        "mini_reto": {
            "pregunta": {
                "es": "¿Qué tipo representa los coeficientes de una combinación lineal infinita en potencia pero finita en soporte?",
                "en": "Which type represents coefficients of a linear combination with finite support?",
                "pt": "Qual tipo representa os coeficientes de uma combinação linear com suporte finito?",
            },
            "opciones": {
                "es": ["ι →₀ R (Finsupp)", "ι → R", "Set R"],
                "en": ["ι →₀ R (Finsupp)", "ι → R", "Set R"],
                "pt": ["ι →₀ R (Finsupp)", "ι → R", "Set R"],
            },
            "indice_correcto": 0,
            "explicacion": {
                "es": "`ι →₀ R` (`Finsupp`) garantiza que solo un número finito de coeficientes sean distintos de cero.",
                "en": "`ι →₀ R` (`Finsupp`) ensures only finitely many coefficients are nonzero.",
                "pt": "`ι →₀ R` (`Finsupp`) garante que apenas um número finito de coeficientes seja não nulo.",
            },
        },
        "preguntas_json": [
            {
                "id": 1,
                "pregunta": {
                    "es": "¿Cómo construye Mathlib4 `Submodule.span R s`?",
                    "en": "How does Mathlib4 construct `Submodule.span R s`?",
                    "pt": "Como o Mathlib4 constrói `Submodule.span R s`?",
                },
                "opciones": {
                    "es": [
                        "Como el ínfimo `sInf { p | s ⊆ p }`",
                        "Como la unión de todos los subespacios",
                        "Como el núcleo de la identidad",
                        "Como el producto cartesiano de s",
                    ],
                    "en": [
                        "As the infimum `sInf { p | s ⊆ p }`",
                        "As the union of all subspaces",
                        "As the kernel of the identity map",
                        "As the Cartesian product of s",
                    ],
                    "pt": [
                        "Como o ínfimo `sInf { p | s ⊆ p }`",
                        "Como a união de todos os subespaços",
                        "Como o núcleo da identidade",
                        "Como o produto cartesiano de s",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 2,
                "pregunta": {
                    "es": "¿Qué equivalencia establece `Submodule.span_le`?",
                    "en": "What equivalence does `Submodule.span_le` state?",
                    "pt": "Qual equivalência `Submodule.span_le` estabelece?",
                },
                "opciones": {
                    "es": [
                        "Submodule.span R s ≤ p ↔ s ⊆ p",
                        "Submodule.span R s = ⊤ ↔ s = Set.univ",
                        "p ≤ Submodule.span R s ↔ p = ⊥",
                        "s ⊆ p ↔ s = p",
                    ],
                    "en": [
                        "Submodule.span R s ≤ p ↔ s ⊆ p",
                        "Submodule.span R s = ⊤ ↔ s = Set.univ",
                        "p ≤ Submodule.span R s ↔ p = ⊥",
                        "s ⊆ p ↔ s = p",
                    ],
                    "pt": [
                        "Submodule.span R s ≤ p ↔ s ⊆ p",
                        "Submodule.span R s = ⊤ ↔ s = Set.univ",
                        "p ≤ Submodule.span R s ↔ p = ⊥",
                        "s ⊆ p ↔ s = p",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 3,
                "pregunta": {
                    "es": "Si `v ≠ 0` en un K-espacio vectorial, ¿qué propiedad tiene `span K {v}` según `nonzero_span_atom`?",
                    "en": "If `v ≠ 0` in a K-vector space, what property does `span K {v}` have by `nonzero_span_atom`?",
                    "pt": "Se `v ≠ 0` em um K-espaço vetorial, qual propriedade `span K {v}` possui segundo `nonzero_span_atom`?",
                },
                "opciones": {
                    "es": [
                        "Es un átomo (`IsAtom`) en el retículo de subespacios",
                        "Es igual al espacio completo ⊤",
                        "Es igual al subespacio trivial ⊥",
                        "No contiene a v",
                    ],
                    "en": [
                        "It is an atom (`IsAtom`) in the subspace lattice",
                        "It equals the entire space ⊤",
                        "It equals the trivial subspace ⊥",
                        "It does not contain v",
                    ],
                    "pt": [
                        "É um átomo (`IsAtom`) no reticulado de subespaços",
                        "É igual ao espaço completo ⊤",
                        "É igual ao subespaço trivial ⊥",
                        "Não contém v",
                    ],
                },
                "indice_correcto": 0,
            },
        ],
    },
    {
        "orden": 4,
        "clave_raiz": "LinearIndependent",
        "asset_html": "modulo_4.html",
        "traducciones": {
            "es": {
                "titulo": "Módulo 4: Independencia Lineal",
                "descripcion": "Caracterización mediante el núcleo trivial de combinaciones lineales y criterios de extensión e inyectividad.",
            },
            "en": {
                "titulo": "Module 4: Linear Independence",
                "descripcion": "Characterization via trivial kernel of linear combinations and criteria for extension and injectivity.",
            },
            "pt": {
                "titulo": "Módulo 4: Independência Linear",
                "descripcion": "Caracterização pelo núcleo trivial das combinações lineares e critérios de extensão e injetividade.",
            },
        },
        "objetos": [
            {
                "nombre": "LinearIndependent",
                "nivel": 4,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Defs.lean",
                "enunciado_formal": "def LinearIndependent (R : Type*) {ι M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (v : ι → M) : Prop := LinearMap.ker (Finsupp.linearCombination R v) = ⊥",
                "formula_latex": r"\operatorname{LinearIndependent}_R(v) \iff \ker(\Phi_v) = \{0\}",
                "dependencias_previas": ["Module", "Finsupp.linearCombination", "LinearMap.ker"],
                "traducciones": {
                    "es": {
                        "titulo": "Definición de Independencia Lineal",
                        "explicacion": "Una familia v es linealmente independiente exactamente cuando su operador de combinación lineal es inyectivo (núcleo trivial).",
                    },
                    "en": {
                        "titulo": "Linear Independence Definition",
                        "explicacion": "A family v is linearly independent precisely when its linear combination map is injective (trivial kernel).",
                    },
                    "pt": {
                        "titulo": "Definição de Independência Linear",
                        "explicacion": "Uma família v é linearmente independente exatamente quando seu operador de combinação linear é injetivo (núcleo trivial).",
                    },
                },
            },
            {
                "nombre": "linearIndependent_iff",
                "nivel": 5,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Defs.lean",
                "enunciado_formal": "theorem linearIndependent_iff {v : ι → M} : LinearIndependent R v ↔ ∀ l, Finsupp.linearCombination R v l = 0 → l = 0",
                "formula_latex": r"\operatorname{LI}(v) \iff \left(\sum_i c_i v_i = 0 \implies \forall i,\, c_i = 0\right)",
                "dependencias_previas": ["LinearIndependent", "Finsupp.linearCombination"],
                "traducciones": {
                    "es": {
                        "titulo": "Criterio de Combinación Nula",
                        "explicacion": "Traduce la independencia lineal a la forma clásica: la única combinación que da cero es la trivial.",
                    },
                    "en": {
                        "titulo": "Zero Combination Criterion",
                        "explicacion": "Translates linear independence to the classical form: only the zero coefficients sum to zero.",
                    },
                    "pt": {
                        "titulo": "Critério da Combinação Nula",
                        "explicacion": "Traduz a independência linear para a forma clássica: a única combinação que resulta em zero é a trivial.",
                    },
                },
            },
            {
                "nombre": "linearIndependent_empty",
                "nivel": 5,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
                "enunciado_formal": "theorem linearIndependent_empty (R M : Type*) [Semiring R] [AddCommMonoid M] [Module R M] : LinearIndependent R (fun x : Empty => (Empty.elim x : M))",
                "formula_latex": r"\operatorname{LinearIndependent}_R(\emptyset)",
                "dependencias_previas": ["LinearIndependent"],
                "traducciones": {
                    "es": {
                        "titulo": "Independencia del Conjunto Vacío",
                        "explicacion": "Caso base de inducción: la familia vacía de vectores es siempre linealmente independiente por vacuidad.",
                    },
                    "en": {
                        "titulo": "Empty Family Independence",
                        "explicacion": "Induction base case: the empty family of vectors is vacuously linearly independent.",
                    },
                    "pt": {
                        "titulo": "Independência do Conjunto Vazio",
                        "explicacion": "Caso base de indução: a família vazia de vetores é sempre linearmente independente por vacuidade.",
                    },
                },
            },
            {
                "nombre": "LinearIndependent.ne_zero",
                "nivel": 5,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
                "enunciado_formal": "theorem LinearIndependent.ne_zero {v : ι → M} (hv : LinearIndependent R v) [Nontrivial R] (i : ι) : v i ≠ 0",
                "formula_latex": r"\operatorname{LI}(v) \implies \forall i,\; v_i \neq 0",
                "dependencias_previas": ["LinearIndependent", "Module.zero_smul"],
                "traducciones": {
                    "es": {
                        "titulo": "Ausencia del Vector Cero",
                        "explicacion": "Sobre un anillo no trivial, ningún miembro de una familia independiente puede ser el vector cero.",
                    },
                    "en": {
                        "titulo": "No Zero Vectors",
                        "explicacion": "Over a nontrivial ring, no member of a linearly independent family can be zero.",
                    },
                    "pt": {
                        "titulo": "Ausência do Vetor Zero",
                        "explicacion": "Sobre um anel não trivial, nenhum membro de uma família independente pode ser o vetor zero.",
                    },
                },
            },
            {
                "nombre": "LinearIndependent.mono",
                "nivel": 5,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
                "enunciado_formal": "theorem LinearIndependent.mono {s t : Set M} (h : s ⊆ t) (hv : LinearIndependent R ((↑) : t → M)) : LinearIndependent R ((↑) : s → M)",
                "formula_latex": r"S \subseteq T \land \operatorname{LI}(T) \implies \operatorname{LI}(S)",
                "dependencias_previas": ["LinearIndependent", "linearIndependent_iff"],
                "traducciones": {
                    "es": {
                        "titulo": "Herencia a Subconjuntos",
                        "explicacion": "Todo subconjunto de un conjunto linealmente independiente hereda la independencia lineal.",
                    },
                    "en": {
                        "titulo": "Subset Inheritance",
                        "explicacion": "Every subset of a linearly independent set remains linearly independent.",
                    },
                    "pt": {
                        "titulo": "Herança para Subconjuntos",
                        "explicacion": "Todo subconjunto de um conjunto linearmente independente permanece linearmente independente.",
                    },
                },
            },
            {
                "nombre": "LinearIndependent.insert",
                "nivel": 5,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
                "enunciado_formal": "theorem LinearIndependent.insert {s : Set M} {x : M} (hs : LinearIndependent R ((↑) : s → M)) (hx : x ∉ Submodule.span R s) : LinearIndependent R ((↑) : insert x s → M)",
                "formula_latex": r"\operatorname{LI}(S) \land x \notin \operatorname{span}(S) \implies \operatorname{LI}(S \cup \{x\})",
                "dependencias_previas": ["LinearIndependent", "Submodule.mem_span_insert"],
                "traducciones": {
                    "es": {
                        "titulo": "Inserción Independiente",
                        "explicacion": "Añadir un vector que no pertenece al generado de s preserva la independencia lineal.",
                    },
                    "en": {
                        "titulo": "Independent Insertion",
                        "explicacion": "Adjoining a vector outside the span of s preserves linear independence.",
                    },
                    "pt": {
                        "titulo": "Inserção Independente",
                        "explicacion": "Adicionar um vetor fora do gerado de s preserva a independência linear.",
                    },
                },
            },
            {
                "nombre": "LinearIndependent.map'",
                "nivel": 5,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
                "enunciado_formal": "theorem LinearIndependent.map' {v : ι → M} (hv : LinearIndependent R v) (f : M →ₗ[R] M₂) (hf : Submodule.span R (Set.range v) ⊓ LinearMap.ker f = ⊥) : LinearIndependent R (f ∘ v)",
                "formula_latex": r"\operatorname{span}(v) \cap \ker(f) = \{0\} \implies \operatorname{LI}(f \circ v)",
                "dependencias_previas": ["LinearIndependent", "LinearMap.ker", "Submodule.span"],
                "traducciones": {
                    "es": {
                        "titulo": "Imagen bajo Mapa Inyectivo",
                        "explicacion": "Un mapa lineal inyectivo sobre el generado de v transforma una familia independiente en otra independiente.",
                    },
                    "en": {
                        "titulo": "Image under Injective Map",
                        "explicacion": "A linear map injective on the span of v maps an independent family to an independent family.",
                    },
                    "pt": {
                        "titulo": "Imagem sob Mapa Injetivo",
                        "explicacion": "Um mapa linear injetivo no gerado de v transforma uma família independente em outra independente.",
                    },
                },
            },
            {
                "nombre": "Basis.ofVectorSpaceIndex.linearIndependent",
                "nivel": 6,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "theorem ofVectorSpaceIndex.linearIndependent : LinearIndependent K ((↑) : ofVectorSpaceIndex K V → V)",
                "formula_latex": r"\operatorname{LinearIndependent}_K(\operatorname{ofVectorSpaceIndex}(K, V))",
                "dependencias_previas": ["LinearIndependent", "Basis.ofVectorSpaceIndex"],
                "traducciones": {
                    "es": {
                        "titulo": "Independencia del Índice Canónico",
                        "explicacion": "Certifica que el conjunto seleccionado por el lema de Zorn para construir una base es linealmente independiente.",
                    },
                    "en": {
                        "titulo": "Independence of Canonical Basis Index",
                        "explicacion": "Certifies that the maximal subset chosen via Zorn's lemma for a basis is linearly independent.",
                    },
                    "pt": {
                        "titulo": "Independência do Índice Canônico",
                        "explicacion": "Certifica que o conjunto selecionado via lema de Zorn para construir uma base é linearmente independente.",
                    },
                },
            },
        ],
        "mini_reto": {
            "pregunta": {
                "es": "¿Qué condición debe cumplir `x` respecto a `s` para aplicar `LinearIndependent.insert`?",
                "en": "What condition must `x` satisfy with respect to `s` to apply `LinearIndependent.insert`?",
                "pt": "Qual condição `x` deve cumprir em relação a `s` para aplicar `LinearIndependent.insert`?",
            },
            "opciones": {
                "es": [
                    "x ∉ Submodule.span R s",
                    "x ∈ Submodule.span R s",
                    "x = 0",
                ],
                "en": [
                    "x ∉ Submodule.span R s",
                    "x ∈ Submodule.span R s",
                    "x = 0",
                ],
                "pt": [
                    "x ∉ Submodule.span R s",
                    "x ∈ Submodule.span R s",
                    "x = 0",
                ],
            },
            "indice_correcto": 0,
            "explicacion": {
                "es": "Si `x` ya estuviera en `span R s`, sería combinación lineal de `s` y rompería la independencia.",
                "en": "If `x` were in `span R s`, it would be a linear combination of `s` and break independence.",
                "pt": "Se `x` estivesse em `span R s`, seria combinação linear de `s` e quebraria a independência.",
            },
        },
        "preguntas_json": [
            {
                "id": 1,
                "pregunta": {
                    "es": "¿Cómo define Mathlib4 el predicado `LinearIndependent R v`?",
                    "en": "How does Mathlib4 define the predicate `LinearIndependent R v`?",
                    "pt": "Como o Mathlib4 define o predicado `LinearIndependent R v`?",
                },
                "opciones": {
                    "es": [
                        "LinearMap.ker (Finsupp.linearCombination R v) = ⊥",
                        "Submodule.span R (Set.range v) = ⊤",
                        "Finsupp.linearCombination R v = 0",
                        "v = fun _ => 0",
                    ],
                    "en": [
                        "LinearMap.ker (Finsupp.linearCombination R v) = ⊥",
                        "Submodule.span R (Set.range v) = ⊤",
                        "Finsupp.linearCombination R v = 0",
                        "v = fun _ => 0",
                    ],
                    "pt": [
                        "LinearMap.ker (Finsupp.linearCombination R v) = ⊥",
                        "Submodule.span R (Set.range v) = ⊤",
                        "Finsupp.linearCombination R v = 0",
                        "v = fun _ => 0",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 2,
                "pregunta": {
                    "es": "¿Por qué `LinearIndependent.ne_zero` exige `[Nontrivial R]`?",
                    "en": "Why does `LinearIndependent.ne_zero` require `[Nontrivial R]`?",
                    "pt": "Por que `LinearIndependent.ne_zero` exige `[Nontrivial R]`?",
                },
                "opciones": {
                    "es": [
                        "Porque en el anillo nulo `1 = 0`, todo módulo es trivial y `0` sería independiente",
                        "Porque R debe ser finito",
                        "Porque se divide entre el vector",
                        "Porque M debe ser de dimensión infinita",
                    ],
                    "en": [
                        "Because in the zero ring `1 = 0`, every module is trivial and `0` would be independent",
                        "Because R must be finite",
                        "Because we divide by the vector",
                        "Because M must be infinite-dimensional",
                    ],
                    "pt": [
                        "Porque no anel nulo `1 = 0`, todo módulo é trivial e `0` seria independente",
                        "Porque R deve ser finito",
                        "Porque dividimos pelo vetor",
                        "Porque M deve ter dimensão infinita",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 3,
                "pregunta": {
                    "es": "¿Qué hipótesis necesita `LinearIndependent.map'` sobre el mapa lineal `f`?",
                    "en": "Which hypothesis does `LinearIndependent.map'` require on the linear map `f`?",
                    "pt": "Qual hipótese `LinearIndependent.map'` exige sobre o mapa linear `f`?",
                },
                "opciones": {
                    "es": [
                        "Submodule.span R (Set.range v) ⊓ LinearMap.ker f = ⊥",
                        "LinearMap.ker f = ⊤",
                        "f = 0",
                        "Set.range v = ∅",
                    ],
                    "en": [
                        "Submodule.span R (Set.range v) ⊓ LinearMap.ker f = ⊥",
                        "LinearMap.ker f = ⊤",
                        "f = 0",
                        "Set.range v = ∅",
                    ],
                    "pt": [
                        "Submodule.span R (Set.range v) ⊓ LinearMap.ker f = ⊥",
                        "LinearMap.ker f = ⊤",
                        "f = 0",
                        "Set.range v = ∅",
                    ],
                },
                "indice_correcto": 0,
            },
        ],
    },
    {
        "orden": 5,
        "clave_raiz": "Basis",
        "asset_html": "modulo_5.html",
        "traducciones": {
            "es": {
                "titulo": "Módulo 5: Bases y Dimensión",
                "descripcion": "Equivalencia de coordenadas, teorema de extensión a una base, cardinalidad de espacios finitos y banderas.",
            },
            "en": {
                "titulo": "Module 5: Bases and Dimension",
                "descripcion": "Coordinate equivalence, basis extension theorem, cardinality of finite vector spaces, and flags.",
            },
            "pt": {
                "titulo": "Módulo 5: Bases e Dimensão",
                "descripcion": "Equivalência de coordenadas, teorema de extensão de base, cardinalidade de espaços finitos e bandeiras.",
            },
        },
        "objetos": [
            {
                "nombre": "Module.Basis",
                "nivel": 5,
                "tipo": "structure",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/Defs.lean",
                "enunciado_formal": "structure Module.Basis (ι : Type*) (R : Type*) (M : Type*) [Semiring R] [AddCommMonoid M] [Module R M] where repr : M ≃ₗ[R] (ι →₀ R)",
                "formula_latex": r"M \simeq_R (\iota \to_0 R)",
                "dependencias_previas": ["LinearIndependent", "Submodule.span"],
                "traducciones": {
                    "es": {
                        "titulo": "Estructura Basis (Base)",
                        "explicacion": "Una base se representa directamente mediante el isomorfismo lineal `repr` que asigna a cada vector sus coordenadas únicas.",
                    },
                    "en": {
                        "titulo": "Basis Structure",
                        "explicacion": "A basis is represented directly by the linear equivalence `repr` assigning each vector its unique coordinates.",
                    },
                    "pt": {
                        "titulo": "Estrutura Basis (Base)",
                        "explicacion": "Uma base é representada diretamente pelo isomorfismo linear `repr` que atribui a cada vetor suas coordenadas únicas.",
                    },
                },
            },
            {
                "nombre": "Basis.repr",
                "nivel": 6,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/Defs.lean",
                "enunciado_formal": "def Basis.repr (b : Module.Basis ι R M) : M ≃ₗ[R] (ι →₀ R)",
                "formula_latex": r"b.\mathrm{repr}(x) = (c_i)_{i \in \iota} \iff x = \sum_i c_i b_i",
                "dependencias_previas": ["Module.Basis", "Finsupp.linearCombination"],
                "traducciones": {
                    "es": {
                        "titulo": "Isomorfismo de Coordenadas",
                        "explicacion": "Convierte cualquier vector del espacio en su representación única como función de soporte finito en la base.",
                    },
                    "en": {
                        "titulo": "Coordinate Representation",
                        "explicacion": "Converts any vector into its unique finitely supported coordinate representation in the basis.",
                    },
                    "pt": {
                        "titulo": "Isomorfismo de Coordenadas",
                        "explicacion": "Converte qualquer vetor do espaço em sua representação única como função de suporte finito na base.",
                    },
                },
            },
            {
                "nombre": "Basis.extend",
                "nivel": 6,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "noncomputable def extend (hs : LinearIndependent K ((↑) : s → V)) : Basis (hs.extend (subset_univ s)) K V",
                "formula_latex": r"\operatorname{LI}(s) \implies \exists B \supseteq s : \operatorname{Basis}(B, K, V)",
                "dependencias_previas": ["LinearIndependent", "Module.Basis"],
                "traducciones": {
                    "es": {
                        "titulo": "Teorema de Extensión a Base",
                        "explicacion": "Extiende cualquier subconjunto linealmente independiente s a una base completa del espacio vectorial V.",
                    },
                    "en": {
                        "titulo": "Basis Extension Theorem",
                        "explicacion": "Extends any linearly independent subset s to a full basis of the vector space V.",
                    },
                    "pt": {
                        "titulo": "Teorema de Extensão de Base",
                        "explicacion": "Estende qualquer subconjunto linearmente independente s para uma base completa do espaço vetorial V.",
                    },
                },
            },
            {
                "nombre": "Basis.exists_basis",
                "nivel": 7,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "theorem exists_basis : ∃ s : Set V, Nonempty (Basis s K V)",
                "formula_latex": r"\forall V,\; \exists s \subseteq V : \operatorname{Nonempty}(\operatorname{Basis}(s, K, V))",
                "dependencias_previas": ["Basis.extend", "linearIndependent_empty"],
                "traducciones": {
                    "es": {
                        "titulo": "Existencia de Base (Hamel)",
                        "explicacion": "Extendiendo el conjunto vacío mediante el lema de Zorn se prueba que todo espacio vectorial tiene al menos una base.",
                    },
                    "en": {
                        "titulo": "Existence of a Basis (Hamel)",
                        "explicacion": "Extending the empty set via Zorn's lemma proves every vector space possesses a basis.",
                    },
                    "pt": {
                        "titulo": "Existência de Base (Hamel)",
                        "explicacion": "Estendendo o conjunto vazio via lema de Zorn prova-se que todo espaço vetorial possui uma base.",
                    },
                },
            },
            {
                "nombre": "Basis.ofVectorSpaceIndex",
                "nivel": 7,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "noncomputable def ofVectorSpaceIndex : Set V",
                "formula_latex": r"\mathcal{B}_V \subseteq V",
                "dependencias_previas": ["Basis.extend"],
                "traducciones": {
                    "es": {
                        "titulo": "Índice Canónico de Base",
                        "explicacion": "Subconjunto maximal independiente elegido para indexar la base canónica de un espacio vectorial.",
                    },
                    "en": {
                        "titulo": "Canonical Basis Index Set",
                        "explicacion": "Maximal linearly independent subset chosen to index the canonical basis of a vector space.",
                    },
                    "pt": {
                        "titulo": "Índice Canônico de Base",
                        "explicacion": "Subconjunto maximal independente escolhido para indexar a base canônica de um espaço vetorial.",
                    },
                },
            },
            {
                "nombre": "Basis.ofVectorSpace",
                "nivel": 8,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "noncomputable def ofVectorSpace : Basis (ofVectorSpaceIndex K V) K V",
                "formula_latex": r"\operatorname{Basis}(\mathcal{B}_V, K, V)",
                "dependencias_previas": ["Basis.ofVectorSpaceIndex", "Basis.extend"],
                "traducciones": {
                    "es": {
                        "titulo": "Base Canónica del Espacio",
                        "explicacion": "Construye una instancia explícita (no computable) de base para cualquier K-espacio vectorial V.",
                    },
                    "en": {
                        "titulo": "Canonical Space Basis",
                        "explicacion": "Constructs an explicit (noncomputable) basis instance for any K-vector space V.",
                    },
                    "pt": {
                        "titulo": "Base Canônica do Espaço",
                        "explicacion": "Constrói uma instância explícita (não computável) de base para qualquer K-espaço vetorial V.",
                    },
                },
            },
            {
                "nombre": "VectorSpace.card_fintype",
                "nivel": 8,
                "tipo": "theorem",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/VectorSpace.lean",
                "enunciado_formal": "theorem VectorSpace.card_fintype [Fintype K] [Fintype V] : ∃ n : ℕ, card V = card K ^ n",
                "formula_latex": r"|V| = |K|^n \quad (\exists n \in \mathbb{N})",
                "dependencias_previas": ["Basis.exists_basis", "Basis.repr"],
                "traducciones": {
                    "es": {
                        "titulo": "Cardinalidad de Espacios Finitos",
                        "explicacion": "Gracias a la biyección de coordenadas `Basis.repr`, el número de vectores es una potencia del cuerpo base.",
                    },
                    "en": {
                        "titulo": "Finite Vector Space Cardinality",
                        "explicacion": "Using the coordinate equivalence `Basis.repr`, the number of vectors is a power of the base field size.",
                    },
                    "pt": {
                        "titulo": "Cardinalidade de Espaços Finitos",
                        "explicacion": "Graças à bijeção de coordenadas `Basis.repr`, o número de vetores é uma potência do corpo base.",
                    },
                },
            },
            {
                "nombre": "Basis.flag",
                "nivel": 8,
                "tipo": "def",
                "archivo_origen": "Mathlib/LinearAlgebra/Basis/Flag.lean",
                "enunciado_formal": "def flag (b : Basis (Fin n) R M) (k : Fin (n + 1)) : Submodule R M",
                "formula_latex": r"0 = V_0 \subsetneq V_1 \subsetneq \dots \subsetneq V_n = M",
                "dependencias_previas": ["Module.Basis", "Submodule.span"],
                "traducciones": {
                    "es": {
                        "titulo": "Bandera Completa de Subespacios",
                        "explicacion": "Para una base ordenada finita de tamaño n, define la cadena estrictamente creciente de subespacios de dimensión 0 a n.",
                    },
                    "en": {
                        "titulo": "Complete Flag of Subspaces",
                        "explicacion": "For a finite ordered basis of size n, defines the strictly increasing chain of subspaces from dimension 0 to n.",
                    },
                    "pt": {
                        "titulo": "Bandeira Completa de Subespaços",
                        "explicacion": "Para uma base ordenada finita de tamanho n, define a cadeia estritamente crescente de subespaços de dimensão 0 a n.",
                    },
                },
            },
        ],
        "mini_reto": {
            "pregunta": {
                "es": "Si un cuerpo finito K tiene 3 elementos y un K-espacio vectorial V tiene dimensión 4, ¿cuál es |V| según `VectorSpace.card_fintype`?",
                "en": "If a finite field K has 3 elements and a K-vector space V has dimension 4, what is |V| by `VectorSpace.card_fintype`?",
                "pt": "Se um corpo finito K tem 3 elementos e um K-espaço vetorial V tem dimensão 4, qual é |V| segundo `VectorSpace.card_fintype`?",
            },
            "opciones": {
                "es": ["81 (= 3^4)", "12 (= 3 × 4)", "64 (= 4^3)"],
                "en": ["81 (= 3^4)", "12 (= 3 × 4)", "64 (= 4^3)"],
                "pt": ["81 (= 3^4)", "12 (= 3 × 4)", "64 (= 4^3)"],
            },
            "indice_correcto": 0,
            "explicacion": {
                "es": "`Basis.repr` da una biyección con `Fin 4 → 𝔽₃`, cuyo cardinal es `3^4 = 81`.",
                "en": "`Basis.repr` gives a bijection with `Fin 4 → 𝔽₃`, whose cardinality is `3^4 = 81`.",
                "pt": "`Basis.repr` dá uma bijeção com `Fin 4 → 𝔽₃`, cujo cardinal é `3^4 = 81`.",
            },
        },
        "preguntas_json": [
            {
                "id": 1,
                "pregunta": {
                    "es": "¿Qué devuelve el campo `repr` de una `Basis ι R M` en Mathlib4?",
                    "en": "What does the `repr` field of `Basis ι R M` return in Mathlib4?",
                    "pt": "O que retorna o campo `repr` de uma `Basis ι R M` no Mathlib4?",
                },
                "opciones": {
                    "es": [
                        "Una equivalencia lineal `M ≃ₗ[R] (ι →₀ R)`",
                        "Un escalar en R",
                        "Un subconjunto finito de ι",
                        "El núcleo del espacio",
                    ],
                    "en": [
                        "A linear equivalence `M ≃ₗ[R] (ι →₀ R)`",
                        "A scalar in R",
                        "A finite subset of ι",
                        "The kernel of the space",
                    ],
                    "pt": [
                        "Uma equivalência linear `M ≃ₗ[R] (ι →₀ R)`",
                        "Um escalar em R",
                        "Um subconjunto finito de ι",
                        "O núcleo do espaço",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 2,
                "pregunta": {
                    "es": "¿Por qué `Basis.extend` y `Basis.ofVectorSpace` están marcados como `noncomputable`?",
                    "en": "Why are `Basis.extend` and `Basis.ofVectorSpace` marked `noncomputable`?",
                    "pt": "Por que `Basis.extend` e `Basis.ofVectorSpace` são marcados como `noncomputable`?",
                },
                "opciones": {
                    "es": [
                        "Porque su existencia depende del Axioma de Elección / Lema de Zorn",
                        "Porque Lean 4 no soporta tipos genéricos",
                        "Porque solo funcionan para n = 0",
                        "Porque usan aritmética de punto flotante",
                    ],
                    "en": [
                        "Because their existence relies on the Axiom of Choice / Zorn's Lemma",
                        "Because Lean 4 does not support generic types",
                        "Because they only work for n = 0",
                        "Because they use floating-point arithmetic",
                    ],
                    "pt": [
                        "Porque sua existência depende do Axioma da Escolha / Lema de Zorn",
                        "Porque Lean 4 não suporta tipos genéricos",
                        "Porque só funcionam para n = 0",
                        "Porque usam aritmética de ponto flutuante",
                    ],
                },
                "indice_correcto": 0,
            },
            {
                "id": 3,
                "pregunta": {
                    "es": "¿Cuántos subespacios contiene la cadena `b.flag k` cuando `b : Basis (Fin n) R M`?",
                    "en": "How many subspaces are in the chain `b.flag k` when `b : Basis (Fin n) R M`?",
                    "pt": "Quantos subespaços existem na cadeia `b.flag k` quando `b : Basis (Fin n) R M`?",
                },
                "opciones": {
                    "es": ["n + 1 subespacios (de ⊥ a ⊤)", "n - 1 subespacios", "2^n subespacios", "Exactamente 2 subespacios"],
                    "en": ["n + 1 subspaces (from ⊥ to ⊤)", "n - 1 subspaces", "2^n subspaces", "Exactly 2 subspaces"],
                    "pt": ["n + 1 subespaços (de ⊥ a ⊤)", "n - 1 subespaços", "2^n subespaços", "Exatamente 2 subespaços"],
                },
                "indice_correcto": 0,
            },
        ],
    },
]


FINAL_EVALUATION: dict[str, Any] = {
    "titulo": "Evaluación Final: Espacios Vectoriales en Mathlib4",
    "puntaje_minimo": 70,
    "traducciones": {
        "es": {
            "titulo": "Evaluación Final: Espacios Vectoriales en Mathlib4",
            "descripcion": "Examen integrador sobre axiomas de módulo, subespacios, span, independencia lineal y bases en Lean 4.",
        },
        "en": {
            "titulo": "Final Exam: Vector Spaces in Mathlib4",
            "descripcion": "Comprehensive assessment covering module axioms, subspaces, span, linear independence, and bases in Lean 4.",
        },
        "pt": {
            "titulo": "Avaliação Final: Espaços Vetoriais no Mathlib4",
            "descripcion": "Exame integrador sobre axiomas de módulo, subespaços, span, independência linear e bases no Lean 4.",
        },
    },
    "preguntas_json": [
        {
            "id": 1,
            "pregunta": {
                "es": "¿Cuál de las siguientes dependencias es requisito directo para definir `LinearIndependent` en Mathlib4?",
                "en": "Which of the following is a direct prerequisite to define `LinearIndependent` in Mathlib4?",
                "pt": "Qual das seguintes dependências é pré-requisito direto para definir `LinearIndependent` no Mathlib4?",
            },
            "opciones": {
                "es": [
                    "Finsupp.linearCombination y LinearMap.ker",
                    "Basis.flag y VectorSpace.card_fintype",
                    "Submodule.exists_isCompl y neg_smul",
                    "map_rat_smul y nonzero_span_atom",
                ],
                "en": [
                    "Finsupp.linearCombination and LinearMap.ker",
                    "Basis.flag and VectorSpace.card_fintype",
                    "Submodule.exists_isCompl and neg_smul",
                    "map_rat_smul and nonzero_span_atom",
                ],
                "pt": [
                    "Finsupp.linearCombination e LinearMap.ker",
                    "Basis.flag e VectorSpace.card_fintype",
                    "Submodule.exists_isCompl e neg_smul",
                    "map_rat_smul e nonzero_span_atom",
                ],
            },
            "indice_correcto": 0,
        },
        {
            "id": 2,
            "pregunta": {
                "es": "Si `p : Submodule K V` cumple `p < ⊤`, ¿qué garantiza `Submodule.exists_le_ker_of_lt_top`?",
                "en": "If `p : Submodule K V` satisfies `p < ⊤`, what does `Submodule.exists_le_ker_of_lt_top` guarantee?",
                "pt": "Se `p : Submodule K V` satisfaz `p < ⊤`, o que garante `Submodule.exists_le_ker_of_lt_top`?",
            },
            "opciones": {
                "es": [
                    "Existe un funcional lineal f ≠ 0 tal que p ≤ ker f",
                    "Existe un vector v ∈ p tal que v ≠ 0",
                    "p es igual a ⊥",
                    "V tiene dimensión finita",
                ],
                "en": [
                    "There exists a nonzero linear functional f such that p ≤ ker f",
                    "There exists a vector v ∈ p such that v ≠ 0",
                    "p equals ⊥",
                    "V is finite-dimensional",
                ],
                "pt": [
                    "Existe um funcional linear f ≠ 0 tal que p ≤ ker f",
                    "Existe um vetor v ∈ p tal que v ≠ 0",
                    "p é igual a ⊥",
                    "V tem dimensão finita",
                ],
            },
            "indice_correcto": 0,
        },
        {
            "id": 3,
            "pregunta": {
                "es": "¿Qué propiedad algebraica expresa `Submodule.span_le` entre conjuntos y subespacios?",
                "en": "Which algebraic property does `Submodule.span_le` express between sets and subspaces?",
                "pt": "Qual propriedade algébrica `Submodule.span_le` expressa entre conjuntos e subespaços?",
            },
            "opciones": {
                "es": [
                    "Una inserción de Galois entre inclusión de conjuntos y orden de subespacios",
                    "La ortogonalidad de dos bases",
                    "La conmutatividad del cuerpo de escalares",
                    "La existencia de inversos multiplicativos",
                ],
                "en": [
                    "A Galois insertion between set inclusion and subspace ordering",
                    "Orthogonality of two bases",
                    "Commutativity of the scalar field",
                    "Existence of multiplicative inverses",
                ],
                "pt": [
                    "Uma inserção de Galois entre inclusão de conjuntos e ordem de subespaços",
                    "Ortogonalidade de duas bases",
                    "Comutatividade do corpo de escalares",
                    "Existência de inversos multiplicativos",
                ],
            },
            "indice_correcto": 0,
        },
        {
            "id": 4,
            "pregunta": {
                "es": "¿Qué resultado permite probar `Basis.exists_basis` a partir del conjunto vacío?",
                "en": "Which result enables proving `Basis.exists_basis` starting from the empty set?",
                "pt": "Qual resultado permite provar `Basis.exists_basis` a partir do conjunto vazio?",
            },
            "opciones": {
                "es": [
                    "linearIndependent_empty combinado con Basis.extend",
                    "smul_zero combinado con neg_smul",
                    "map_rat_smul combinado con LinearMap.ker",
                    "Basis.flag combinado con Submodule.span_eq",
                ],
                "en": [
                    "linearIndependent_empty combined with Basis.extend",
                    "smul_zero combined with neg_smul",
                    "map_rat_smul combined with LinearMap.ker",
                    "Basis.flag combined with Submodule.span_eq",
                ],
                "pt": [
                    "linearIndependent_empty combinado com Basis.extend",
                    "smul_zero combinado com neg_smul",
                    "map_rat_smul combinado com LinearMap.ker",
                    "Basis.flag combinado com Submodule.span_eq",
                ],
            },
            "indice_correcto": 0,
        },
        {
            "id": 5,
            "pregunta": {
                "es": "En `Basis ι R M`, ¿cómo se verifica que todo vector tiene una descomposición única en la base?",
                "en": "In `Basis ι R M`, how is unique decomposition of every vector in the basis captured?",
                "pt": "Em `Basis ι R M`, como é capturada a decomposição única de cada vetor na base?",
            },
            "opciones": {
                "es": [
                    "Mediante el isomorfismo lineal `repr : M ≃ₗ[R] (ι →₀ R)`",
                    "Mediante un orden total en M",
                    "Exigiendo que ι sea finito",
                    "Mediante `Submodule.neg_mem`",
                ],
                "en": [
                    "Via the linear equivalence `repr : M ≃ₗ[R] (ι →₀ R)`",
                    "Via a total order on M",
                    "By requiring ι to be finite",
                    "Via `Submodule.neg_mem`",
                ],
                "pt": [
                    "Por meio da equivalência linear `repr : M ≃ₗ[R] (ι →₀ R)`",
                    "Por meio de uma ordem total em M",
                    "Exigindo que ι seja finito",
                    "Por meio de `Submodule.neg_mem`",
                ],
            },
            "indice_correcto": 0,
        },
    ],
}


UI_STRINGS: dict[str, dict[str, str]] = {
    "es": {
        "badge": "Curso Lean 4 · Mathlib4",
        "objects_heading": "Objetos Formales Clave",
        "deps_label": "Dependencias previas:",
        "no_deps": "Definición raíz (sin prerrequisitos internos)",
        "dep_card_title": "Definición / Lema Previo",
        "source_label": "Origen:",
        "challenge_heading": "Mini-Reto Interactivo",
        "verify_btn": "Verificar respuesta",
        "correct_msg": "¡Correcto! ",
        "wrong_msg": "Respuesta incorrecta. Intenta de nuevo.",
        "select_msg": "Selecciona una opción antes de verificar.",
        "complete_btn": "Completar lección y continuar al quiz",
        "completed_toast": "Progreso enviado a la app.",
    },
    "en": {
        "badge": "Lean 4 Course · Mathlib4",
        "objects_heading": "Key Formal Declarations",
        "deps_label": "Prerequisites:",
        "no_deps": "Root definition (no internal prerequisites)",
        "dep_card_title": "Prerequisite Lemma / Definition",
        "source_label": "Source:",
        "challenge_heading": "Interactive Mini-Challenge",
        "verify_btn": "Check answer",
        "correct_msg": "Correct! ",
        "wrong_msg": "Incorrect answer. Try again.",
        "select_msg": "Select an option before checking.",
        "complete_btn": "Complete lesson and open quiz",
        "completed_toast": "Progress sent to the app.",
    },
    "pt": {
        "badge": "Curso Lean 4 · Mathlib4",
        "objects_heading": "Declarações Formais-Chave",
        "deps_label": "Dependências prévias:",
        "no_deps": "Definição raiz (sem pré-requisitos internos)",
        "dep_card_title": "Lema / Definição Prévia",
        "source_label": "Origem:",
        "challenge_heading": "Mini-Desafio Interativo",
        "verify_btn": "Verificar resposta",
        "correct_msg": "Correto! ",
        "wrong_msg": "Resposta incorreta. Tente novamente.",
        "select_msg": "Selecione uma opção antes de verificar.",
        "complete_btn": "Concluir lição e abrir quiz",
        "completed_toast": "Progresso enviado para o app.",
    },
}


def merge_with_extracted_graph(extracted: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """Sincroniza enunciados formales y rutas reales desde curso_espacios_vectoriales.json."""
    modules_out: list[dict[str, Any]] = []
    for mod in MODULES_CATALOG:
        enriched_objs: list[dict[str, Any]] = []
        for obj in mod["objetos"]:
            item = dict(obj)
            match = extracted.get(item["nombre"])
            if match:
                item["archivo_origen"] = match.get("archivo_origen") or item["archivo_origen"]
                item["enunciado_formal"] = match.get("enunciado_formal") or item["enunciado_formal"]
                item["tipo"] = match.get("tipo") or item["tipo"]
            enriched_objs.append(item)

        modules_out.append(
            {
                "orden": mod["orden"],
                "clave_raiz": mod["clave_raiz"],
                "titulo": mod["traducciones"]["es"]["titulo"],
                "asset_html": mod["asset_html"],
                "traducciones": mod["traducciones"],
                "objetos": enriched_objs,
                "mini_reto": mod["mini_reto"],
                "evaluacion": {
                    "titulo": f"Evaluación del Módulo {mod['orden']}",
                    "puntaje_minimo": 70,
                    "traducciones": {
                        "es": {"titulo": f"Evaluación del Módulo {mod['orden']}"},
                        "en": {"titulo": f"Module {mod['orden']} Quiz"},
                        "pt": {"titulo": f"Avaliação do Módulo {mod['orden']}"},
                    },
                    "preguntas_json": mod["preguntas_json"],
                },
            }
        )
    return modules_out


def build_definitions_index(modules: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Crea un diccionario global de definiciones para tarjetas de dependencias clicables."""
    index: dict[str, dict[str, Any]] = {}
    for mod in modules:
        for obj in mod["objetos"]:
            index[obj["nombre"]] = {
                "nombre": obj["nombre"],
                "tipo": obj["tipo"],
                "archivo_origen": obj["archivo_origen"],
                "enunciado_formal": obj["enunciado_formal"],
                "formula_latex": obj["formula_latex"],
                "traducciones": obj["traducciones"],
            }
    return index


def render_lesson_html(mod: dict[str, Any], defs_index: dict[str, dict[str, Any]]) -> str:
    """Renderiza una leccion HTML5 autocontenida con KaTeX, chips interactivos, i18n y FlutterBridge."""
    module_num = mod["orden"]
    payload_json = json.dumps(
        {
            "modulo": module_num,
            "traducciones": mod["traducciones"],
            "objetos": mod["objetos"],
            "mini_reto": mod["mini_reto"],
            "definitions": defs_index,
            "ui": UI_STRINGS,
        },
        ensure_ascii=False,
    )
    # Evita cerrar prematuramente el bloque <script>
    payload_json = payload_json.replace("</", "<\\/")
    page_title = html.escape(mod["traducciones"]["es"]["titulo"])

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>{page_title}</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <style>
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --surface-alt: #273449;
      --border: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-soft: rgba(56, 189, 248, 0.14);
      --ok: #22c55e;
      --ok-soft: rgba(34, 197, 94, 0.14);
      --err: #ef4444;
      --err-soft: rgba(239, 68, 68, 0.14);
      --code-bg: #020617;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 16px 14px 40px;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    .container {{ max-width: 760px; margin: 0 auto; }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 14px;
      flex-wrap: wrap;
    }}
    .badge {{
      display: inline-block;
      padding: 4px 10px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.03em;
    }}
    .lang-pills {{ display: flex; gap: 6px; }}
    .lang-btn {{
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      border-radius: 8px;
      padding: 5px 10px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }}
    .lang-btn.active {{
      border-color: var(--accent);
      color: var(--accent);
      background: var(--accent-soft);
    }}
    h1 {{ font-size: 1.35rem; margin: 0 0 8px; line-height: 1.3; }}
    .lead {{ margin: 0 0 20px; color: var(--muted); font-size: 0.95rem; }}
    .section-title {{
      font-size: 1.05rem;
      margin: 22px 0 12px;
      color: var(--accent);
      font-weight: 700;
    }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 14px;
      margin-bottom: 14px;
    }}
    .card-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
      margin-bottom: 6px;
    }}
    .card-title {{ font-size: 1rem; font-weight: 700; margin: 0; }}
    .kind-pill {{
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      padding: 2px 8px;
      border-radius: 6px;
      background: var(--surface-alt);
      color: #cbd5e1;
      white-space: nowrap;
    }}
    .decl-name {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12px;
      color: var(--accent);
      margin-bottom: 8px;
      word-break: break-word;
    }}
    .explanation {{ font-size: 0.92rem; color: #e2e8f0; margin: 0 0 10px; }}
    .math-box {{
      background: var(--surface-alt);
      border-radius: 10px;
      padding: 10px 12px;
      margin-bottom: 10px;
      overflow-x: auto;
      text-align: center;
      font-size: 0.98rem;
    }}
    pre.lean-code {{
      margin: 0 0 10px;
      padding: 11px 12px;
      background: var(--code-bg);
      border: 1px solid #1e293b;
      border-left: 3px solid var(--accent);
      border-radius: 10px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 12.2px;
      line-height: 1.45;
      color: #e2e8f0;
      overflow-x: auto;
      white-space: pre-wrap;
      word-break: break-word;
    }}
    .meta-source {{ font-size: 11.5px; color: var(--muted); margin-bottom: 8px; }}
    .deps-row {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }}
    .deps-label {{ font-size: 12px; color: var(--muted); font-weight: 600; }}
    .chip {{
      border: 1px solid var(--accent);
      background: var(--accent-soft);
      color: #bae6fd;
      border-radius: 999px;
      padding: 5px 11px;
      font-size: 12px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      cursor: pointer;
    }}
    .chip.active {{ background: var(--accent); color: #0f172a; font-weight: 700; }}
    .dep-card {{
      margin-top: 10px;
      background: #0b1324;
      border: 1px solid var(--accent);
      border-radius: 10px;
      padding: 11px 12px;
      display: none;
    }}
    .dep-card.open {{ display: block; }}
    .dep-card-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 6px;
    }}
    .dep-card-label {{ font-size: 11px; color: var(--accent); font-weight: 700; text-transform: uppercase; }}
    .dep-close {{
      border: none;
      background: transparent;
      color: var(--muted);
      font-size: 16px;
      cursor: pointer;
      padding: 2px 6px;
    }}
    .challenge-card {{
      background: var(--surface);
      border: 1px solid var(--accent);
      border-radius: 14px;
      padding: 16px;
      margin-top: 20px;
    }}
    .option-btn {{
      width: 100%;
      text-align: left;
      background: var(--surface-alt);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 10px;
      padding: 11px 12px;
      margin-bottom: 8px;
      font-size: 0.92rem;
      cursor: pointer;
    }}
    .option-btn.selected {{ border-color: var(--accent); background: var(--accent-soft); }}
    .primary-btn {{
      width: 100%;
      border: none;
      border-radius: 12px;
      padding: 13px 16px;
      font-size: 0.96rem;
      font-weight: 700;
      cursor: pointer;
      background: var(--accent);
      color: #0f172a;
      margin-top: 6px;
    }}
    .complete-btn {{
      width: 100%;
      border: none;
      border-radius: 12px;
      padding: 15px 16px;
      font-size: 1rem;
      font-weight: 800;
      cursor: pointer;
      background: var(--ok);
      color: #052e16;
      margin-top: 18px;
    }}
    .feedback {{
      margin-top: 10px;
      padding: 10px 12px;
      border-radius: 10px;
      font-size: 0.9rem;
      display: none;
    }}
    .feedback.ok {{ display: block; background: var(--ok-soft); border: 1px solid var(--ok); color: #bbf7d0; }}
    .feedback.err {{ display: block; background: var(--err-soft); border: 1px solid var(--err); color: #fecaca; }}
  </style>
</head>
<body>
  <div class="container">
    <div class="topbar">
      <span id="course-badge" class="badge"></span>
      <div class="lang-pills">
        <button class="lang-btn" data-lang="es" onclick="window.setLanguage('es')">ES</button>
        <button class="lang-btn" data-lang="en" onclick="window.setLanguage('en')">EN</button>
        <button class="lang-btn" data-lang="pt" onclick="window.setLanguage('pt')">PT</button>
      </div>
    </div>

    <h1 id="module-title"></h1>
    <p id="module-desc" class="lead"></p>

    <div id="objects-heading" class="section-title"></div>
    <div id="objects-list"></div>

    <div class="challenge-card">
      <div id="challenge-heading" class="section-title" style="margin-top:0"></div>
      <p id="challenge-question" style="margin-top:0;font-weight:600;"></p>
      <div id="challenge-options"></div>
      <button id="verify-btn" class="primary-btn" onclick="verifyChallenge()"></button>
      <div id="challenge-feedback" class="feedback"></div>
    </div>

    <button id="complete-btn" class="complete-btn" onclick="completeLesson()"></button>
    <div id="complete-toast" class="feedback"></div>
  </div>

  <script>
    const LESSON_DATA = {payload_json};
    let currentLang = 'es';
    let selectedOption = null;
    const openDeps = {{}};

    function getInitialLanguage() {{
      const params = new URLSearchParams(window.location.search);
      const qLang = (params.get('lang') || '').toLowerCase();
      return ['es', 'en', 'pt'].includes(qLang) ? qLang : 'es';
    }}

    function escapeHtml(str) {{
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }}

    function renderMathElements() {{
      document.querySelectorAll('[data-latex]').forEach((el) => {{
        const tex = el.getAttribute('data-latex') || '';
        if (window.katex && typeof window.katex.render === 'function') {{
          try {{
            window.katex.render(tex, el, {{ displayMode: true, throwOnError: false }});
          }} catch (_) {{
            el.textContent = tex;
          }}
        }} else {{
          el.textContent = tex;
        }}
      }});
    }}

    function toggleDependency(cardIdx, depName) {{
      openDeps[cardIdx] = openDeps[cardIdx] === depName ? null : depName;
      renderObjects();
    }}

    function renderObjects() {{
      const ui = LESSON_DATA.ui[currentLang];
      const container = document.getElementById('objects-list');
      container.innerHTML = '';

      LESSON_DATA.objetos.forEach((obj, idx) => {{
        const tr = obj.traducciones[currentLang] || obj.traducciones.es;
        const deps = obj.dependencias_previas || [];
        const activeDep = openDeps[idx] || null;

        let depsHtml = '';
        if (deps.length === 0) {{
          depsHtml = `<span class="deps-label">${{escapeHtml(ui.no_deps)}}</span>`;
        }} else {{
          depsHtml = `<span class="deps-label">${{escapeHtml(ui.deps_label)}}</span>` +
            deps.map((d) => {{
              const cls = activeDep === d ? 'chip active' : 'chip';
              return `<button type="button" class="${{cls}}" onclick="toggleDependency(${{idx}}, '${{d.replace(/'/g, "\\\\'")}}')">${{escapeHtml(d)}}</button>`;
            }}).join('');
        }}

        let depCardHtml = '';
        if (activeDep && LESSON_DATA.definitions[activeDep]) {{
          const defObj = LESSON_DATA.definitions[activeDep];
          const defTr = defObj.traducciones[currentLang] || defObj.traducciones.es;
          depCardHtml = `
            <div class="dep-card open">
              <div class="dep-card-head">
                <span class="dep-card-label">${{escapeHtml(ui.dep_card_title)}} · ${{escapeHtml(defObj.nombre)}}</span>
                <button type="button" class="dep-close" onclick="toggleDependency(${{idx}}, '${{activeDep.replace(/'/g, "\\\\'")}}')">✕</button>
              </div>
              <p class="explanation" style="margin-bottom:8px;"><strong>${{escapeHtml(defTr.titulo)}}:</strong> ${{escapeHtml(defTr.explicacion)}}</p>
              <pre class="lean-code" style="margin-bottom:4px;">${{escapeHtml(defObj.enunciado_formal)}}</pre>
              <div class="meta-source">${{escapeHtml(ui.source_label)}} ${{escapeHtml(defObj.archivo_origen)}}</div>
            </div>`;
        }}

        const card = document.createElement('div');
        card.className = 'card';
        card.innerHTML = `
          <div class="card-header">
            <h3 class="card-title">${{escapeHtml(tr.titulo)}}</h3>
            <span class="kind-pill">${{escapeHtml(obj.tipo)}} · L${{obj.nivel}}</span>
          </div>
          <div class="decl-name">${{escapeHtml(obj.nombre)}}</div>
          <p class="explanation">${{escapeHtml(tr.explicacion)}}</p>
          <div class="math-box" data-latex="${{escapeHtml(obj.formula_latex)}}"></div>
          <pre class="lean-code">${{escapeHtml(obj.enunciado_formal)}}</pre>
          <div class="meta-source">${{escapeHtml(ui.source_label)}} ${{escapeHtml(obj.archivo_origen)}}</div>
          <div class="deps-row">${{depsHtml}}</div>
          ${{depCardHtml}}
        `;
        container.appendChild(card);
      }});

      renderMathElements();
    }}

    function renderChallenge() {{
      const ui = LESSON_DATA.ui[currentLang];
      const reto = LESSON_DATA.mini_reto;
      document.getElementById('challenge-heading').textContent = ui.challenge_heading;
      document.getElementById('challenge-question').textContent = reto.pregunta[currentLang] || reto.pregunta.es;
      document.getElementById('verify-btn').textContent = ui.verify_btn;

      const optionsBox = document.getElementById('challenge-options');
      optionsBox.innerHTML = '';
      const opts = reto.opciones[currentLang] || reto.opciones.es;
      opts.forEach((optText, idx) => {{
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = selectedOption === idx ? 'option-btn selected' : 'option-btn';
        btn.textContent = optText;
        btn.onclick = () => {{
          selectedOption = idx;
          renderChallenge();
        }};
        optionsBox.appendChild(btn);
      }});
    }}

    function verifyChallenge() {{
      const ui = LESSON_DATA.ui[currentLang];
      const reto = LESSON_DATA.mini_reto;
      const fb = document.getElementById('challenge-feedback');
      if (selectedOption === null) {{
        fb.className = 'feedback err';
        fb.textContent = ui.select_msg;
        return;
      }}
      if (selectedOption === reto.indice_correcto) {{
        fb.className = 'feedback ok';
        fb.textContent = ui.correct_msg + (reto.explicacion[currentLang] || reto.explicacion.es);
      }} else {{
        fb.className = 'feedback err';
        fb.textContent = ui.wrong_msg;
      }}
    }}

    function completeLesson() {{
      const payload = JSON.stringify({{ action: 'complete_lesson', modulo: LESSON_DATA.modulo }});
      if (typeof FlutterBridge !== 'undefined' && FlutterBridge && typeof FlutterBridge.postMessage === 'function') {{
        FlutterBridge.postMessage(payload);
      }}
      const toast = document.getElementById('complete-toast');
      toast.className = 'feedback ok';
      toast.textContent = LESSON_DATA.ui[currentLang].completed_toast;
    }}

    window.setLanguage = function(lang) {{
      const normalized = String(lang || '').toLowerCase();
      if (!['es', 'en', 'pt'].includes(normalized)) return;
      currentLang = normalized;

      document.querySelectorAll('.lang-btn').forEach((btn) => {{
        btn.classList.toggle('active', btn.getAttribute('data-lang') === currentLang);
      }});

      const ui = LESSON_DATA.ui[currentLang];
      const modTr = LESSON_DATA.traducciones[currentLang] || LESSON_DATA.traducciones.es;
      document.documentElement.lang = currentLang;
      document.getElementById('course-badge').textContent = ui.badge;
      document.getElementById('module-title').textContent = modTr.titulo;
      document.getElementById('module-desc').textContent = modTr.descripcion;
      document.getElementById('objects-heading').textContent = ui.objects_heading;
      document.getElementById('complete-btn').textContent = ui.complete_btn;

      renderObjects();
      renderChallenge();
    }};

    document.addEventListener('DOMContentLoaded', () => {{
      window.setLanguage(getInitialLanguage());
      window.addEventListener('load', renderMathElements);
    }});
  </script>
</body>
</html>
"""


def main() -> None:
    extracted = load_extracted_graph()
    modules = merge_with_extracted_graph(extracted)
    defs_index = build_definitions_index(modules)

    SEEDER_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    seeder_payload = {
        "curso": {
            "codigo": "MAT-ALG-401",
            "titulo": "Álgebra Lineal Formal en Lean 4 / Mathlib4",
            "nivel": "Intermedio-Avanzado",
            "duracion_horas": 24,
            "traducciones": {
                "es": {
                    "titulo": "Álgebra Lineal Formal en Lean 4 / Mathlib4",
                    "descripcion": "Curso modular basado en el grafo topológico de Mathlib4: desde axiomas de módulo hasta bases y dimensión.",
                },
                "en": {
                    "titulo": "Formal Linear Algebra in Lean 4 / Mathlib4",
                    "descripcion": "Modular course derived from Mathlib4's topological dependency graph: from module axioms to bases and dimension.",
                },
                "pt": {
                    "titulo": "Álgebra Linear Formal em Lean 4 / Mathlib4",
                    "descripcion": "Curso modular baseado no grafo topológico do Mathlib4: dos axiomas de módulo às bases e dimensão.",
                },
            },
        },
        "modulos": modules,
        "evaluacion_final": FINAL_EVALUATION,
    }
    with SEEDER_OUTPUT_PATH.open("w", encoding="utf-8") as fh:
        json.dump(seeder_payload, fh, ensure_ascii=False, indent=2)

    LESSONS_DIR.mkdir(parents=True, exist_ok=True)
    created_files: list[Path] = [SEEDER_OUTPUT_PATH]
    for mod in modules:
        lesson_path = LESSONS_DIR / mod["asset_html"]
        lesson_html = render_lesson_html(mod, defs_index)
        with lesson_path.open("w", encoding="utf-8") as fh:
            fh.write(lesson_html)
        created_files.append(lesson_path)

    for path in created_files:
        print(path.relative_to(ROOT_DIR).as_posix())


if __name__ == "__main__":
    main()
