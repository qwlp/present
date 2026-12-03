// Authors: Sokpiseth Thin, Panya Phal, Phirom Sean
// Group 1: Riverside Library

/**
 * A Riverside Library book identified by its book number.
 *
 * @author Sokpiseth Thin
 * @author Panya Phal
 * @author Phirom Sean
 */
public class Book {
    /** The identifying book number. */
    private int bookNumber;

    /** The title of the book. */
    private String title;

    /** The publication year. */
    private int year;

    /**
     * Creates a book with its identifying number, title and publication year.
     *
     * @param bookNumber the number used to identify this book
     * @param title the book title
     * @param year the publication year
     */
    public Book(int bookNumber, String title, int year) {
        this.bookNumber = bookNumber;
        this.title = title;
        this.year = year;
    }

    /**
     * Returns the identifying book number.
     *
     * @return the book number
     */
    public int getBookNumber() {
        return bookNumber;
    }

    /**
     * Returns the book title.
     *
     * @return the title
     */
    public String getTitle() {
        return title;
    }

    /**
     * Returns the publication year.
     *
     * @return the publication year
     */
    public int getYear() {
        return year;
    }

    /**
     * Returns a readable summary of this book.
     *
     * @return the book number, title and year
     */
    @Override
    public String toString() {
        return "Book #" + bookNumber + " | " + title + " (" + year + ")";
    }
}
