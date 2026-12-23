# Chapter 5 — Optional offline lab
Existing Bash 4+ needed for advanced terminators; no network or install. In the classroom directory:
1. `bash -n branches.sh && bash -n patterns.sh` — syntax validation.
2. `printf '1\n' | bash branches.sh` — local summary; status 0.
3. `printf '2\n' | bash branches.sh` — local details; status 0.
4. `printf '3\n' | bash branches.sh` — summary then details.
5. `printf '3\n' | bash branches.sh --fail-summary` — summary failure; status 7; details must not run.
6. `printf 'q\n' | bash branches.sh` — exit 0. Invalid, blank or EOF should return 2.
7. `bash patterns.sh` — exact, ext, literal star, fallback, first, first, forced, first, matched, unmatched=0, matched-failure=1 (one per line).
8. `bash -c 'case bad in "*") printf "literal\n";; esac; printf "status=%s\n" "$?"'` — status=0, no literal output.
9. `bash -c 'case bad in *) printf "fallback\n";; esac'` — fallback.
No files modified by scripts. No cleanup needed.

## Original review
- Does case support numeric greater-than directly? No; use if/arithmetic.
- Does "*" match any word? No, literal star; * matches any.
- Why put default last? Earlier broad matching shadows later clauses.
- What is unmatched case status? Zero unless custom fallback.
- What differs between ;& and ;;&? Execute next body vs retest next pattern.
- Does A && B run both in parallel? No, sequential with B only after success.
- Does case menu establish authorization? No.
No mandatory HTB question appears in this section.
