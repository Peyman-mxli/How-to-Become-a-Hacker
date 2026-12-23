#!/bin/bash
# Original pattern/terminator examples; requires Bash 4+.
for word in report.txt notes.txt '*' unknown; do
    case "$word" in
        report.txt) printf 'exact\n' ;;
        *.txt) printf 'ext\n' ;;
        "*") printf 'literal star\n' ;;
        *) printf 'fallback\n' ;;
    esac
done
case demo in d*) printf 'first\n' ;; *o) printf 'second\n' ;; esac
case demo in d*) printf 'first\n' ;& nomatch) printf 'forced\n' ;; esac
case demo in d*) printf 'first\n' ;;& nomatch) printf 'not run\n' ;; *o) printf 'matched\n' ;; esac
case absent in known) false ;; esac
printf 'unmatched=%s\n' "$?"
case known in known) false ;; esac
printf 'matched-failure=%s\n' "$?"
