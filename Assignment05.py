# Discrete Structures (CSCI 220)
# July 2024
# Assignment 5 - Evaluating and Ranking Functions
# Andrew Haller

# Acknowledgements:
# I used the following sites: https://stackoverflow.com/questions/30558087/is-from-matplotlib-import-pyplot-as-plt-import-matplotlib-pyplot-as-plt

import inspect
from math import log, factorial
import pandas as pd
from matplotlib import pyplot as plt


# [1] Copy the function from Assignment #1 that gives the content of a function, i.e. the code just after the return statement.

def func_body(f):
    body = inspect.getsource(f)  # gets the code
    idx = body.index("return")  # get the part after return
    return body[7 + idx:].strip()


#[2] Define several different functions called f0, f1, f2, f3, etc. Let f0 be the Identity Function, i.e. f(n) = n. Let f1 thru f10 be the functions that appear in Slide 50 of Chapter 3.  Then define functions f11-f20 using the functions from the Final Exam for Summer 2023, Session 2, Problem 3.

def f0(n):
    return n


def f1(n):
    return 1.5 ** n


def f2(n):
    return 8 * n ** 3 + 17 * n ** 2 + 111


def f3(n):
    return log(n) ** 2


def f4(n):
    return 2 ** n


def f5(n):
    return log(log(n))


def f6(n):
    return n ** 2 * log(n) ** 3


def f7(n):
    return 2 ** n * (n ** 2 + 1)


def f8(n):
    return n ** 3 + n * (log(n) ** 2)


def f9(n):
    return 10000


def f10(n):
    return factorial(n)


def get_func_name(f):
    return f.__name__ + " " + func_body(f)


#[3] Define a function compute_values() to evaluate all functions in a list for a set of values of n.

def eval_funcs(funcs, inputs):
    dict_funcs = {}
    for func in funcs:
        funcName = get_func_name(func)
        dict_funcs[funcName] = {}
        for n in inputs:
            dict_funcs[funcName][n] = log(func(n))
    return dict_funcs


#[4] Define a function print_values() to print the values of the functions for different inputs, both as is and ranked by the last column..

def print_values(dict_funcs, ranked=False):
    print("List of functions", "ranked" if ranked else "unranked")
    pd.set_option("display.max_rows", 500)
    pd.set_option("display.max_columns", 500)
    pd.set_option("display.width", 1000)
    df = pd.DataFrame.from_dict(dict_funcs).T
    if ranked:
        df = df.sort_values(by=[df.columns[-1]])
    print(df)


#[5] Define a function plot_graph() to plot the graph. Use both the name of the function and its content as the labels

def plot_values(file_name, dict_funcs, inputs, funcs):
    func_num = 0
    plt.xticks([j for j in range(len(inputs))], [str(n) for n in inputs])
    for func in funcs:
        funcName = get_func_name(func)
        func_num += 1
        d = dict_funcs[funcName]
        x_axis = [j + 0.05 * func_num for j in range(len(inputs))]
        y_axis = [d[i] for i in inputs]
        plt.bar(x_axis, y_axis, width=0.05, alpha=0.75, label=func_body(func))
    plt.legend()
    plt.title("Value of functions")
    plt.xlabel("n")
    plt.ylabel("log f(n)")
    plt.savefig(file_name)
    plt.show()


#[6] Define a function process_functions(functions, inputs) that does the calculating, tabulating, and plotting:

def process_functions(assn, funcs, inputs):
    dict_funcs = eval_funcs(funcs, inputs)
    plot_values(assn + '.png', dict_funcs, inputs, funcs)
    print_values(dict_funcs, False)
    print_values(dict_funcs, True)


def main():
    #[7] Run the code for two batches of functions f0-f10 and f11-f20.

    assn = "Assignment05"
    inputs1 = [10 * i for i in range(1, 11)]
    inputs2 = [100 * i for i in range(1, 11)]
    funcs = [f0, f1, f2, f3, f4, f5, f6, f7, f8, f9, f10]
    process_functions(assn, funcs, inputs1)
    process_functions(assn, funcs, inputs2)


if __name__ == "__main__":
    main()
