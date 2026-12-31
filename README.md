![Ayush Kumar · Full-stack developer](assets/ayush.svg)

I build web apps and tools with TypeScript and Python. I like tracking down bugs, especially when they take me from the interface all the way to the database.

## Selected projects

**[EventProof](https://github.com/AyushKumar-FSD/EventProof)** · [Compare handlers ↗](https://ayushkumar-fsd.github.io/EventProof/#guide)<br>
Send a payment confirmation twice and compare the orders each webhook handler creates.

**[TruthSync](https://github.com/AyushKumar-FSD/TruthSync)** · [Check an answer ↗](https://truthsync-demo.onrender.com/)<br>
When a policy changes, see which AI answers need updating and which passages explain why.

**[Erasure](https://github.com/AyushKumar-FSD/Erasure)** · [Preview a deletion ↗](https://erasure-demo.onrender.com/)<br>
Trace a customer’s data across PostgreSQL tables and preview what a deletion request would change.

**[Exam Seat Finder](https://github.com/AyushKumar-FSD/Exam-Seat-Finder)** · [Find a desk ↗](https://ayushkumar-fsd.github.io/Exam-Seat-Finder/)<br>
Plan seating for an exam, find a desk on the hall map and verify a student’s QR slip at the door.

<details>
<summary><strong>One payment, two orders?</strong> A debugging example from EventProof</summary>

A customer pays ₹1,000 once. The gateway sends the same confirmation twice. Both requests return `200 OK`.

The first handler creates **two orders**, one per delivery. The second records the event ID and creates the order in the same transaction. It recognizes the retry and leaves the customer with **one order**.

In a [larger test with 100 simulated payments](https://github.com/AyushKumar-FSD/EventProof/blob/main/docs/benchmarking.md#what-delivery-success-missed), each confirmation arrived four times. Both handlers accepted all 400 requests. One created **400 orders** and the other created **100**.

</details>

---

[LinkedIn](https://www.linkedin.com/in/ayushkumar-fsd) · [Instagram](https://www.instagram.com/ayushinwonderland/) · [All repositories](https://github.com/AyushKumar-FSD?tab=repositories)
