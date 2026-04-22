package io.github.synix4life.euclid;

import static io.github.synix4life.euclid.Algorithm.EuclidianAlgorithm.algorithm;


public class Main {
    public static void main(String[] args){
        try{
            algorithm(5058, 2024);
            algorithm(1337, 42);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}
