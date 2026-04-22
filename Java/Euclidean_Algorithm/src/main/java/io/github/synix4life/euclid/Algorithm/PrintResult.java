package io.github.synix4life.euclid.Algorithm;

import java.util.ArrayList;

public final class PrintResult{
    /**
     * Method to print the result of the extended Euclidean algorithm in its natural form of representation as a table of values
     * @param list The list with the values from the Euclidean Algorithm
     */
    public static void printValues(ArrayList<ArrayList<Integer>> list){
        int len = list.size();
        System.out.printf("%10s %10s %10s %10s %10s%n", "a", "b", "q", "x", "y");
        for (int i = 0; i < len; i++) {
            System.out.printf("%10d %10d %10s %10d %10d%n",
                    list.get(i).get(0),
                    list.get(i).get(1),
                    (i == len - 1 ? " " : list.get(i).get(2)),
                    list.get(i).get(3),
                    list.get(i).get(4)
            );
        }
        System.out.println();
    }
}