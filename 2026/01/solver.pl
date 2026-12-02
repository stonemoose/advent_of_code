#!/usr/bin/env/ swipl

:- use_module(library(dcg/basics)).
:- use_module(library(dcg/high_order)).

:- initialization(main, main).

main() :-
    phrase_from_stream(id_list(IdList), user_input),
    find_things(IdList, P1, P2),
    format('Sorted: ~p', Sorted), nl,
    format('Part 1: ~d', P1), nl,
    format('Part 2: ~d', P2), nl.

id_list(Ids) --> sequence(number, (blank, \+ eos), Ids), blank.

find_things(IdList, P1, P2):-
    sorted_count(IdList, SortedIds),
    append([LeastCommon, _, MostCommon], SortedIds),
    length(MostCommon, 3),
    length(LeastCommon, 3),
    list_product(MostCommon, P1),
    list_product(LeastCommon, P2).


sorted_count(Ids, SortedIds):-
    msort(Ids, SortedList),
    clumped(SortedList, IdCountPairs),
    transpose_pairs(IdCountPairs, CountIdPairs),
    sort(CountIdPairs, SortedKeyPairs),
    pairs_values(SortedKeyPairs, SortedIds).

list_product([], 0).
list_product([Head], Head).
list_product([Head|Tail], Product) :-
    list_product(Tail, Rest),
    Product is Rest * Head.

count_occurences(List, Occurences):-
    findall([Occurences, X], (bagof(true, member(X, List), Xs), length(Xs, Occurences)), Occurences).
