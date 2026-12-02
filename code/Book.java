// Authors: Member 1 (Team Lead), Member 2 (Structure Builder 1), Member 3 (Structure Builder 2)
// Group 1: Riverside Library

public class Book {
    private int bookNumber;
    private String title;
    private int year;

    // Creates a new book record with a book number, title, and publication year.
    public Book(int bookNumber, String title, int year) {
        this.bookNumber = bookNumber;
        this.title = title;
        this.year = year;
    }

    // Returns the unique book number used to identify this book.
    public int getBookNumber() {
        return bookNumber;
    }

    // Returns the title of this book.
    public String getTitle() {
        return title;
    }

    // Returns the publication year of this book.
    public int getYear() {
        return year;
    }

    // Returns a readable text summary of this book record.
    @Override
    public String toString() {
        return "Book #" + bookNumber + " | " + title + " (" + year + ")";
    }
}
