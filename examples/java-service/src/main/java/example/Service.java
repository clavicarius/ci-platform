package example;

public class Service {
    public String greeting() {
        return "Hello from the example service";
    }

    public static void main(String[] args) {
        System.out.println(new Service().greeting());
    }
}

