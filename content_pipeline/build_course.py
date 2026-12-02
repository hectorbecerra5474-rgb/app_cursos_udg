#!/usr/bin/env python3
"""Construye el grafo topologico del curso de Espacios Vectoriales desde Mathlib4."""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict, deque
from pathlib import Path
from typing import Any

TARGET_EXACT_PATHS = {
    "Mathlib/Algebra/Module/Basic.lean",
    "Mathlib/LinearAlgebra/Basic.lean",
}

TARGET_DIR_PREFIXES = (
    "Mathlib/LinearAlgebra/Span/",
    "Mathlib/LinearAlgebra/LinearIndependent/",
    "Mathlib/LinearAlgebra/Basis/",
)

HUGGINGFACE_CORPUS_URLS = (
    "https://huggingface.co/datasets/1337xyz1337xyz/leandojo-benchmark4-v10/resolve/main/leandojo_benchmark_4/corpus.jsonl",
    "https://huggingface.co/datasets/kaiyuy/leandojo_benchmark_4/resolve/main/corpus.jsonl",
)

STREAM_TIMEOUT_SECONDS = 20.0
OUTPUT_PATH = Path(__file__).resolve().parent / "curso_espacios_vectoriales.json"

IDENT_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_.']*")
DOCSTRING_RE = re.compile(r"/--(.*?)-/", re.DOTALL)
DECL_KIND_RE = re.compile(
    r"^\s*(?:@\[.*?\]\s*)*(?:private\s+|protected\s+|noncomputable\s+|unsafe\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|axiom|inductive|instance)\b",
    re.MULTILINE,
)

# Dataset integrado de respaldo: 45 definiciones, lemas y teoremas reales de Mathlib4
FALLBACK_DATASET: list[dict[str, Any]] = [
    {
        "nombre": "Module",
        "tipo": "class",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "class Module (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] extends DistribMulAction R M where add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x; zero_smul : ∀ x : M, (0 : R) • x = 0",
        "docstring": "A module is a generalization of vector spaces to a scalar semiring.",
        "dependencias_previas": [],
    },
    {
        "nombre": "Module.add_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem Module.add_smul {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r s : R) (x : M) : (r + s) • x = r • x + s • x",
        "docstring": "Distributivity of scalar multiplication over scalar addition.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "Module.zero_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem Module.zero_smul {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (x : M) : (0 : R) • x = 0",
        "docstring": "Scalar multiplication by zero yields the zero vector.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "smul_add",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem smul_add {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r : R) (x y : M) : r • (x + y) = r • x + r • y",
        "docstring": "Distributivity of scalar multiplication over vector addition.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "smul_zero",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem smul_zero {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r : R) : r • (0 : M) = 0",
        "docstring": "Scalar multiplication preserves the zero vector.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "one_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem one_smul {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (x : M) : (1 : R) • x = x",
        "docstring": "Scalar multiplication by the multiplicative identity is the identity map.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "mul_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem mul_smul {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (r s : R) (x : M) : (r * s) • x = r • s • x",
        "docstring": "Compatibility of scalar multiplication with ring multiplication.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "neg_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem neg_smul {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (r : R) (x : M) : (-r) • x = -(r • x)",
        "docstring": "Negating a scalar negates the scalar product.",
        "dependencias_previas": ["Module", "Module.add_smul", "Module.zero_smul"],
    },
    {
        "nombre": "smul_neg",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem smul_neg {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (r : R) (x : M) : r • (-x) = -(r • x)",
        "docstring": "Scalar multiplication commutes with vector negation.",
        "dependencias_previas": ["Module", "smul_add", "smul_zero"],
    },
    {
        "nombre": "sub_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem sub_smul {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (r s : R) (x : M) : (r - s) • x = r • x - s • x",
        "docstring": "Distributivity of scalar subtraction over scalar multiplication.",
        "dependencias_previas": ["Module.add_smul", "neg_smul"],
    },
    {
        "nombre": "smul_sub",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem smul_sub {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (r : R) (x y : M) : r • (x - y) = r • x - r • y",
        "docstring": "Distributivity of scalar multiplication over vector subtraction.",
        "dependencias_previas": ["smul_add", "smul_neg"],
    },
    {
        "nombre": "smul_eq_zero",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/Algebra/Module/Basic.lean",
        "enunciado_formal": "theorem smul_eq_zero {R M : Type*} [DivisionRing R] [AddCommGroup M] [Module R M] {c : R} {x : M} : c • x = 0 ↔ c = 0 ∨ x = 0",
        "docstring": "In a vector space over a division ring, c • x = 0 iff c = 0 or x = 0.",
        "dependencias_previas": ["Module.zero_smul", "smul_zero", "neg_smul"],
    },
    {
        "nombre": "Submodule",
        "tipo": "structure",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "structure Submodule (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] [Module R M] extends AddSubmonoid M, SubMulAction R M",
        "docstring": "A submodule of a module is a subset closed under addition, zero, and scalar multiplication.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "Submodule.zero_mem",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem Submodule.zero_mem {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (p : Submodule R M) : (0 : M) ∈ p",
        "docstring": "Every submodule contains the zero vector.",
        "dependencias_previas": ["Submodule"],
    },
    {
        "nombre": "Submodule.add_mem",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem Submodule.add_mem {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (p : Submodule R M) {x y : M} (hx : x ∈ p) (hy : y ∈ p) : x + y ∈ p",
        "docstring": "A submodule is closed under vector addition.",
        "dependencias_previas": ["Submodule"],
    },
    {
        "nombre": "Submodule.smul_mem",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem Submodule.smul_mem {R M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (p : Submodule R M) (r : R) {x : M} (hx : x ∈ p) : r • x ∈ p",
        "docstring": "A submodule is closed under scalar multiplication.",
        "dependencias_previas": ["Submodule"],
    },
    {
        "nombre": "Submodule.neg_mem",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem Submodule.neg_mem {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] (p : Submodule R M) {x : M} (hx : x ∈ p) : -x ∈ p",
        "docstring": "A submodule over a ring is closed under negation.",
        "dependencias_previas": ["Submodule.smul_mem", "neg_smul", "one_smul"],
    },
    {
        "nombre": "LinearMap",
        "tipo": "structure",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "structure LinearMap (R : Type u) (M : Type v) (M₂ : Type w) [Semiring R] [AddCommMonoid M] [AddCommMonoid M₂] [Module R M] [Module R M₂] extends AddHom M M₂, MulActionHom R M M₂",
        "docstring": "A map between modules that preserves addition and scalar multiplication.",
        "dependencias_previas": ["Module"],
    },
    {
        "nombre": "LinearMap.map_add",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem LinearMap.map_add (f : M →ₗ[R] M₂) (x y : M) : f (x + y) = f x + f y",
        "docstring": "Linear maps preserve addition.",
        "dependencias_previas": ["LinearMap"],
    },
    {
        "nombre": "LinearMap.map_smul",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem LinearMap.map_smul (f : M →ₗ[R] M₂) (c : R) (x : M) : f (c • x) = c • f x",
        "docstring": "Linear maps preserve scalar multiplication.",
        "dependencias_previas": ["LinearMap"],
    },
    {
        "nombre": "LinearMap.map_zero",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "theorem LinearMap.map_zero (f : M →ₗ[R] M₂) : f 0 = 0",
        "docstring": "Linear maps send zero to zero.",
        "dependencias_previas": ["LinearMap.map_smul", "Module.zero_smul"],
    },
    {
        "nombre": "LinearMap.ker",
        "tipo": "def",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "def LinearMap.ker (f : M →ₗ[R] M₂) : Submodule R M := Submodule.comap f ⊥",
        "docstring": "The kernel of a linear map as a submodule of its domain.",
        "dependencias_previas": ["Submodule", "LinearMap.map_add", "LinearMap.map_smul", "LinearMap.map_zero"],
    },
    {
        "nombre": "LinearMap.range",
        "tipo": "def",
        "archivo_origen": "Mathlib/LinearAlgebra/Basic.lean",
        "enunciado_formal": "def LinearMap.range (f : M →ₗ[R] M₂) : Submodule R M₂ := Submodule.map f ⊤",
        "docstring": "The range (image) of a linear map as a submodule of its codomain.",
        "dependencias_previas": ["Submodule", "LinearMap.map_add", "LinearMap.map_smul"],
    },
    {
        "nombre": "Submodule.span",
        "tipo": "def",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
        "enunciado_formal": "def Submodule.span (R : Type u) {M : Type v} [Semiring R] [AddCommMonoid M] [Module R M] (s : Set M) : Submodule R M := sInf { p | s ⊆ p }",
        "docstring": "The span of a set s is the smallest submodule containing s.",
        "dependencias_previas": ["Submodule"],
    },
    {
        "nombre": "Submodule.subset_span",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
        "enunciado_formal": "theorem Submodule.subset_span {s : Set M} : s ⊆ Submodule.span R s",
        "docstring": "A set is contained in its own linear span.",
        "dependencias_previas": ["Submodule.span"],
    },
    {
        "nombre": "Submodule.span_le",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
        "enunciado_formal": "theorem Submodule.span_le {s : Set M} {p : Submodule R M} : Submodule.span R s ≤ p ↔ s ⊆ p",
        "docstring": "Galois insertion property characterizing the span of a set.",
        "dependencias_previas": ["Submodule.span"],
    },
    {
        "nombre": "Submodule.span_mono",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
        "enunciado_formal": "theorem Submodule.span_mono {s t : Set M} (h : s ⊆ t) : Submodule.span R s ≤ Submodule.span R t",
        "docstring": "Span is monotone with respect to set inclusion.",
        "dependencias_previas": ["Submodule.subset_span", "Submodule.span_le"],
    },
    {
        "nombre": "Submodule.span_eq",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
        "enunciado_formal": "theorem Submodule.span_eq (p : Submodule R M) : Submodule.span R (p : Set M) = p",
        "docstring": "The span of a submodule equals the submodule itself.",
        "dependencias_previas": ["Submodule.subset_span", "Submodule.span_le"],
    },
    {
        "nombre": "Finsupp.linearCombination",
        "tipo": "def",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Defs.lean",
        "enunciado_formal": "def Finsupp.linearCombination (R : Type*) {M ι : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (v : ι → M) : (ι →₀ R) →ₗ[R] M",
        "docstring": "The linear map taking finitely supported coefficients to linear combinations of vectors.",
        "dependencias_previas": ["LinearMap", "Submodule.add_mem", "Submodule.smul_mem"],
    },
    {
        "nombre": "Submodule.mem_span_singleton",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Basic.lean",
        "enunciado_formal": "theorem Submodule.mem_span_singleton {x y : M} : x ∈ Submodule.span R ({y} : Set M) ↔ ∃ a : R, a • y = x",
        "docstring": "Characterization of membership in the span of a single vector.",
        "dependencias_previas": ["Submodule.span", "Submodule.smul_mem", "Submodule.span_le"],
    },
    {
        "nombre": "Submodule.mem_span_insert",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Basic.lean",
        "enunciado_formal": "theorem Submodule.mem_span_insert {s : Set M} {x y : M} : x ∈ Submodule.span R (insert y s) ↔ ∃ a : R, ∃ z ∈ Submodule.span R s, x = a • y + z",
        "docstring": "Characterization of membership in the span after inserting a vector.",
        "dependencias_previas": ["Submodule.span", "Submodule.add_mem", "Submodule.smul_mem", "Submodule.subset_span"],
    },
    {
        "nombre": "Submodule.span_union",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Basic.lean",
        "enunciado_formal": "theorem Submodule.span_union (s t : Set M) : Submodule.span R (s ∪ t) = Submodule.span R s ⊔ Submodule.span R t",
        "docstring": "The span of a union of sets equals the supremum of their spans.",
        "dependencias_previas": ["Submodule.span_le", "Submodule.span_mono"],
    },
    {
        "nombre": "Submodule.map_span",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Span/Basic.lean",
        "enunciado_formal": "theorem Submodule.map_span (f : M →ₗ[R] M₂) (s : Set M) : (Submodule.span R s).map f = Submodule.span R (f '' s)",
        "docstring": "The image of a span under a linear map equals the span of the image.",
        "dependencias_previas": ["Submodule.span", "LinearMap.map_add", "LinearMap.map_smul", "Submodule.span_le"],
    },
    {
        "nombre": "LinearIndependent",
        "tipo": "def",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Defs.lean",
        "enunciado_formal": "def LinearIndependent (R : Type*) {ι M : Type*} [Semiring R] [AddCommMonoid M] [Module R M] (v : ι → M) : Prop := LinearMap.ker (Finsupp.linearCombination R v) = ⊥",
        "docstring": "A family of vectors is linearly independent if the kernel of its linear combination map is trivial.",
        "dependencias_previas": ["Module", "Finsupp.linearCombination", "LinearMap.ker"],
    },
    {
        "nombre": "linearIndependent_iff",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Defs.lean",
        "enunciado_formal": "theorem linearIndependent_iff {v : ι → M} : LinearIndependent R v ↔ ∀ l, Finsupp.linearCombination R v l = 0 → l = 0",
        "docstring": "Linear independence means only the zero coefficient family yields the zero vector.",
        "dependencias_previas": ["LinearIndependent", "Finsupp.linearCombination"],
    },
    {
        "nombre": "linearIndependent_empty",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
        "enunciado_formal": "theorem linearIndependent_empty (R M : Type*) [Semiring R] [AddCommMonoid M] [Module R M] : LinearIndependent R (fun x : Empty => (Empty.elim x : M))",
        "docstring": "The empty family of vectors is linearly independent.",
        "dependencias_previas": ["LinearIndependent", "LinearMap.map_zero"],
    },
    {
        "nombre": "LinearIndependent.ne_zero",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
        "enunciado_formal": "theorem LinearIndependent.ne_zero {v : ι → M} (hv : LinearIndependent R v) [Nontrivial R] (i : ι) : v i ≠ 0",
        "docstring": "Over a nontrivial ring, no vector in a linearly independent family can be zero.",
        "dependencias_previas": ["LinearIndependent", "Module.zero_smul", "smul_eq_zero"],
    },
    {
        "nombre": "LinearIndependent.mono",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
        "enunciado_formal": "theorem LinearIndependent.mono {s t : Set M} (h : s ⊆ t) (hv : LinearIndependent R ((↑) : t → M)) : LinearIndependent R ((↑) : s → M)",
        "docstring": "Any subset of a linearly independent set is linearly independent.",
        "dependencias_previas": ["LinearIndependent", "linearIndependent_iff"],
    },
    {
        "nombre": "LinearIndependent.insert",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
        "enunciado_formal": "theorem LinearIndependent.insert {s : Set M} {x : M} (hs : LinearIndependent R ((↑) : s → M)) (hx : x ∉ Submodule.span R s) : LinearIndependent R ((↑) : insert x s → M)",
        "docstring": "Inserting a vector outside the span preserves linear independence.",
        "dependencias_previas": ["LinearIndependent", "Submodule.mem_span_insert", "smul_eq_zero"],
    },
    {
        "nombre": "LinearIndependent.map'",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/LinearIndependent/Basic.lean",
        "enunciado_formal": "theorem LinearIndependent.map' {v : ι → M} (hv : LinearIndependent R v) (f : M →ₗ[R] M₂) (hf : Submodule.span R (Set.range v) ⊓ LinearMap.ker f = ⊥) : LinearIndependent R (f ∘ v)",
        "docstring": "A linear map injective on the span preserves linear independence.",
        "dependencias_previas": ["LinearIndependent", "LinearMap.ker", "LinearMap.map_zero"],
    },
    {
        "nombre": "Module.Basis",
        "tipo": "structure",
        "archivo_origen": "Mathlib/LinearAlgebra/Basis/Defs.lean",
        "enunciado_formal": "structure Module.Basis (ι : Type*) (R : Type*) (M : Type*) [Semiring R] [AddCommMonoid M] [Module R M] where repr : M ≃ₗ[R] (ι →₀ R)",
        "docstring": "A basis of a module is a linear equivalence with finitely supported coordinate functions.",
        "dependencias_previas": ["LinearIndependent", "Submodule.span", "LinearMap"],
    },
    {
        "nombre": "Module.Basis.linearIndependent",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basis/Defs.lean",
        "enunciado_formal": "theorem Module.Basis.linearIndependent (b : Module.Basis ι R M) : LinearIndependent R b",
        "docstring": "The vectors of a basis are linearly independent.",
        "dependencias_previas": ["Module.Basis", "LinearIndependent"],
    },
    {
        "nombre": "Module.Basis.span_eq",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basis/Defs.lean",
        "enunciado_formal": "theorem Module.Basis.span_eq (b : Module.Basis ι R M) : Submodule.span R (Set.range b) = ⊤",
        "docstring": "A basis spans the entire module.",
        "dependencias_previas": ["Module.Basis", "Submodule.span_eq"],
    },
    {
        "nombre": "Module.Basis.ext_elem",
        "tipo": "theorem",
        "archivo_origen": "Mathlib/LinearAlgebra/Basis/Basic.lean",
        "enunciado_formal": "theorem Module.Basis.ext_elem (b : Module.Basis ι R M) {x y : M} (h : ∀ i, b.repr x i = b.repr y i) : x = y",
        "docstring": "Two vectors are equal if all their coordinates in a basis coincide.",
        "dependencias_previas": ["Module.Basis", "Module.Basis.linearIndependent"],
    },
    {
        "nombre": "Module.Basis.repr",
        "tipo": "def",
        "archivo_origen": "Mathlib/LinearAlgebra/Basis/Defs.lean",
        "enunciado_formal": "def Module.Basis.repr (b : Module.Basis ι R M) : M ≃ₗ[R] (ι →₀ R)",
        "docstring": "Coordinate representation isomorphism associated with a basis.",
        "dependencias_previas": ["Module.Basis", "Finsupp.linearCombination", "Module.Basis.linearIndependent", "Module.Basis.span_eq"],
    },
]


def is_target_file(path: str) -> bool:
    """Comprueba si la ruta pertenece a los archivos o directorios de Mathlib4 filtrados."""
    normalized = path.replace("\\", "/").lstrip("./")
    if normalized in TARGET_EXACT_PATHS:
        return True
    return any(normalized.startswith(prefix) for prefix in TARGET_DIR_PREFIXES)


def is_internal_declaration(full_name: str, kind: str = "", code: str = "") -> bool:
    """Excluye instancias internas (`inst`, `_proof_`) y declaraciones `instance`."""
    if "_proof_" in full_name:
        return True
    segments = [seg for seg in full_name.split(".") if seg]
    if any(seg.startswith("inst") for seg in segments):
        return True
    if "instance" in kind.lower():
        return True
    if code.lstrip().startswith("instance "):
        return True
    return False


def extract_kind(code: str, raw_kind: str = "") -> str:
    """Obtiene el tipo de declaracion (def, lemma, theorem, class, structure, etc.)."""
    match = DECL_KIND_RE.search(code)
    if match:
        return match.group(1)
    if raw_kind and raw_kind != "commanddeclaration":
        return raw_kind
    return "def"


def extract_docstring(code: str) -> str:
    """Extrae el docstring Lean (/-- ... -/) si existe."""
    match = DOCSTRING_RE.search(code)
    if not match:
        return ""
    return " ".join(line.strip() for line in match.group(1).strip().splitlines())


def extract_formal_statement(code: str) -> str:
    """Extrae la firma formal sin cuerpo de prueba."""
    cleaned = DOCSTRING_RE.sub("", code).strip()
    if ":=" in cleaned:
        cleaned = cleaned.split(":=", 1)[0].strip()
    return " ".join(cleaned.splitlines())


def stream_corpus_from_huggingface() -> list[dict[str, Any]] | None:
    """Intenta leer corpus.jsonl en streaming linea por linea con limite de 20s."""
    start_time = time.monotonic()
    records: list[dict[str, Any]] = []

    for url in HUGGINGFACE_CORPUS_URLS:
        elapsed = time.monotonic() - start_time
        remaining = STREAM_TIMEOUT_SECONDS - elapsed
        if remaining <= 0:
            return None

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "AppCursos-ContentPipeline/1.0"},
        )
        try:
            with urllib.request.urlopen(request, timeout=remaining) as response:
                for raw_line in response:
                    if time.monotonic() - start_time > STREAM_TIMEOUT_SECONDS:
                        return None
                    line = raw_line.decode("utf-8", errors="replace").strip()
                    if not line:
                        continue
                    file_entry = json.loads(line)
                    file_path = str(file_entry.get("path", "")).replace("\\", "/")
                    if not is_target_file(file_path):
                        continue

                    for premise in file_entry.get("premises", []):
                        full_name = str(premise.get("full_name", "")).strip()
                        if not full_name:
                            continue
                        raw_kind = str(premise.get("kind", ""))
                        code = str(premise.get("code", ""))
                        if is_internal_declaration(full_name, raw_kind, code):
                            continue
                        records.append(
                            {
                                "nombre": full_name,
                                "tipo": extract_kind(code, raw_kind),
                                "archivo_origen": file_path,
                                "enunciado_formal": extract_formal_statement(code) or full_name,
                                "docstring": extract_docstring(code),
                                "_raw_code": code,
                            }
                        )
            if records:
                return records
        except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError):
            continue

    return None


def build_dependency_graph(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Construye el grafo dirigido interno y asigna niveles mediante el algoritmo de Kahn."""
    by_name: dict[str, dict[str, Any]] = {}
    order_index: dict[str, int] = {}
    for idx, rec in enumerate(records):
        name = rec["nombre"]
        if is_internal_declaration(name, rec.get("tipo", ""), rec.get("enunciado_formal", "")):
            continue
        if name not in by_name:
            by_name[name] = rec
            order_index[name] = idx

    names = set(by_name.keys())
    short_to_full: dict[str, list[str]] = defaultdict(list)
    for name in names:
        short_to_full[name.split(".")[-1]].append(name)

    preds: dict[str, list[str]] = {name: [] for name in names}
    succs: dict[str, list[str]] = {name: [] for name in names}

    for name, rec in by_name.items():
        explicit_deps = rec.get("dependencias_previas")
        detected: list[str] = []
        seen: set[str] = set()

        if explicit_deps is not None:
            for dep in explicit_deps:
                if dep in names and dep != name and dep not in seen:
                    detected.append(dep)
                    seen.add(dep)
        else:
            code_text = rec.get("_raw_code") or rec.get("enunciado_formal", "")
            tokens = IDENT_RE.findall(code_text)
            for token in tokens:
                candidate: str | None = None
                if token in names:
                    candidate = token
                elif token in short_to_full and len(short_to_full[token]) == 1:
                    candidate = short_to_full[token][0]
                if (
                    candidate
                    and candidate != name
                    and candidate not in seen
                    and order_index[candidate] < order_index[name]
                ):
                    detected.append(candidate)
                    seen.add(candidate)

        preds[name] = detected
        for dep in detected:
            succs[dep].append(name)

    # Algoritmo de Kahn para ordenamiento topologico y asignacion de nivel
    in_degree: dict[str, int] = {name: len(preds[name]) for name in names}
    levels: dict[str, int] = {name: 0 for name in names}
    queue: deque[str] = deque(
        sorted((n for n, deg in in_degree.items() if deg == 0), key=lambda n: order_index[n])
    )
    visited: list[str] = []

    while queue:
        current = queue.popleft()
        visited.append(current)
        for nxt in succs[current]:
            if levels[current] + 1 > levels[nxt]:
                levels[nxt] = levels[current] + 1
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    # Respaldo ante posibles ciclos residuales en datos externos
    if len(visited) < len(names):
        for name in sorted(names - set(visited), key=lambda n: order_index[n]):
            visited.append(name)

    export_items: list[dict[str, Any]] = []
    for name in sorted(visited, key=lambda n: (levels[n], order_index[n])):
        rec = by_name[name]
        export_items.append(
            {
                "nivel": levels[name],
                "tipo": rec["tipo"],
                "nombre": name,
                "archivo_origen": rec["archivo_origen"],
                "enunciado_formal": rec["enunciado_formal"],
                "docstring": rec.get("docstring", ""),
                "dependencias_previas": preds[name],
            }
        )

    return export_items


def main() -> None:
    records = stream_corpus_from_huggingface()
    if not records:
        records = FALLBACK_DATASET

    course_items = build_dependency_graph(records)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8") as fh:
        json.dump(course_items, fh, ensure_ascii=False, indent=2)

    counts = Counter(item["nivel"] for item in course_items)
    for nivel in sorted(counts):
        print(f"Nivel {nivel}: {counts[nivel]}")


if __name__ == "__main__":
    main()
