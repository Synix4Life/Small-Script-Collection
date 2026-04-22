package io.github.synix4life.euclid.Algorithm;

import java.util.ArrayList;

import static io.github.synix4life.euclid.Algorithm.PrintResult.printValues;


public final class EuclidianAlgorithm {
    /**
     * Method to calculate the extended Euclidean algorithm and print it to the console
     * @param value1 First value, which represents 'a' in the algorithm
     * @param value2 Second value, which represent 'b' in the algorithm
     */
    public static void algorithm(int value1, int value2) throws IllegalArgumentException {
        if(value1 < 0 || value2 < 0){
            throw new IllegalArgumentException("Values should be greater than 0");
        }

        var list = new ArrayList<ArrayList<Integer>>();

        int pointer = -1;
        boolean has_ggT;

        while(true) {
            list.add(new ArrayList<>());
            pointer++;

            if (pointer == 0) {
                list.get(pointer).add(value1);
                list.get(pointer).add(value2);
            } else {
                list.get(pointer).add(list.get(pointer - 1).get(1));
                list.get(pointer).add(list.get(pointer - 1).get(0) - list.get(pointer - 1).get(1) * list.get(pointer - 1).get(2));
            }

            if (list.get(pointer).get(1)<2) {
                list.get(pointer).add(null);
                has_ggT = list.get(pointer).get(1) == 0;
                break;
            }
            list.get(pointer).add(GM(list.get(pointer).get(0), list.get(pointer).get(1)));
        }

        list.get(pointer).add(has_ggT ? 1 : 0);
        list.get(pointer).add(has_ggT ? 0 : 1);

        while (pointer != 0) {
            pointer--;
            list.get(pointer).add(list.get(pointer + 1).get(4));
            list.get(pointer).add(
                    list.get(pointer + 1).get(3) - list.get(pointer).get(2) * list.get(pointer + 1).get(4)
            );
        }

        printValues(list);
    }

    /**
     * Method to find the greatest possible whole positive number n, so that first <= second * n
     * GM stand for "Greatest Multiplier", also known as "Max Multiplier"
     * @param first Number, which the result multiplied with the found number should be less equal to
     * @param second Number, which multiplied with n, should be less equal to a
     * @return The greatest multiplier
     */
    private static int GM(Integer first, Integer second){return (int) Math.floor((double) first /second);}
}