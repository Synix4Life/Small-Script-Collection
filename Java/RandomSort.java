import java.util.ArrayList;

public class RandomSort {
    /**
     * Get random position
     * @param boundary Boundary of random position
     * @return Random position to put value
     */
    private static int getRandomPosition(int boundary){
        return (int) Math.random() % boundary;
    }

    /**
     * Check if the array is sorted
     * @param input The array
     * @return Is it sorted?
     */
    private static boolean isSorted(ArrayList<Integer> input){
        for(int i=0; i<input.size()-1; i++){
            if(input.get(i)>input.get(i+1)) return false;
        }
        return true;
    }

    /**
     * Apply RandomSort to an array of values
     * @param input Values
     * @param iterations Maximum iterations (without that, an infinite loop is very likely)
     * @return The sorted Array OR null if max. iterations reached
     * @throws InterruptedException Thread.sleep exception
     */
    public static ArrayList<Integer> randomSort(ArrayList<Integer> input, int iterations){
        for(int i=0; i<iterations; i++){
            var cpy = new ArrayList<Integer>();
            for(int j=0; j<input.size(); j++){
                cpy.add(getRandomPosition(j), input.get(j));
            }
            if(isSorted(input)) return cpy;
            try{
                Thread.sleep(100);
            } catch(InterruptedException e){ 
                e.printStackTrace(); 
            }
        }
        return null;
    }
}
