import java.util.ArrayList;
import java.util.List;

public class ReservationService {
    private final Course course;
    public final List<Reservation> rows = new ArrayList<>();
    public final List<Integer> charges = new ArrayList<>();
    public final List<String> messages = new ArrayList<>();

    public ReservationService(Course course) {
        this.course = course;
    }

    public String reserve(Student s) {
        if (course.seats <= 0) return "FULL";
        //pricing.calculatePricing();
        //charges.add(total);
        course.seats--;
        //rows.add(new Reservation(s.name, course.title, total));
        //String price = String.format(java.util.Locale.ROOT, "%d,%02d €", total / 100, total % 100);
        //messages.add(s.name + ", " + course.title + " u konfirmua për " + price);
        return "CONFIRMED";
    }
}
