# Domain modeling

Resolve a term that people, documents or code use with conflicting meanings, and leave a shared language that the person owns. The result is a set of glossary entries. It includes a decision record only when the choice earns one.

## When this fits

Use this when one word carries two or more meanings and the mismatch has a cost. That cost might be a bug, a wrong report, a confused customer or an argument that keeps coming back. To test a whole plan against the language as it emerges, use [grill-with-docs](grill-with-docs.md). For anything else, use the [selector](router.md).

Ask a question only when its answer changes the result. Ask one at a time, with your guess and its reason. This is not a full interview and has no minimum.

## Steps

1. **Collect real usages.** For each meaning, find a concrete usage and its source. A source can be a code identifier the person shared, a line in a document or the words a person uses. Done when every meaning has at least one example with a source.
2. **Read the existing language.** Check any supplied glossary, decision records and naming conventions before proposing anything. Follow their format, their way of qualifying names by context and their link style. Done when you can name every existing entry that touches the term, or can say that none were supplied.
3. **Find the diverging case.** Describe one concrete situation where the meanings give different answers. Done when the case fits in two sentences and the answer under each meaning is stated.
4. **Offer options.** Common options are separate words, one word qualified by context such as `Billing Account` and `Login Account`, or one meaning kept and the other renamed. For each option, say what changes: code names, documents, what people say and reports. Recommend one and give the reason. The person decides. Done when the person has chosen, or the term is marked unresolved with its diverging case.
5. **Draft entries.** Write one entry per meaning with these parts: term, context, definition, example, a link to the term it is distinct from, and the source. Done when each entry settles the diverging case without the others.
6. **Test for a decision record.** Propose a record only when all three of these hold:
   - Real alternatives were weighed.
   - Reversing the choice would be costly or confusing.
   - A later reader would otherwise reopen the question.

   A record states the context, the decision, each alternative with the reason it lost, the consequences and links to the terms. When the test fails, the entries are enough, and you say which condition failed. Done when the record is drafted or its absence is explained.
7. **Keep history intact.** Leave the text of earlier decisions unchanged. A replacing or refining record links back to the earlier one. The earlier record gains a single forward link line. Done when every affected earlier decision has a forward link, either written or proposed.
8. **Deliver.** By default, every entry, record and link line is a suggestion in the reply, with its exact text and its target. Write only to a document the person named for that kind of change. Then read the document back. Report a change as a record only when the readback matches. Done when each item is labeled record or suggestion, and every unresolved term is listed with its diverging case.

## Example

A community tool library says that members complain their reservations vanish.

- **Code the person pasted.** A `Reservation` row is created when a member clicks Reserve. The row is deleted after 24 hours unless `confirmed_at` is set.
- **Front desk, in the person's words.** "It's not a reservation until we've checked the tool is on the shelf."
- **Existing material.** The glossary has an entry for Loan, written as term, definition and example. Decision DR-3 says that unpicked reservations expire after 24 hours.
- **Diverging case.** A member clicks Reserve at 9pm and nobody confirms. Under the code's meaning, a reservation expired. Under the front desk's meaning there never was one, so telling the member "your reservation expired" is wrong.
- **Options.** The first option renames the click to Request and keeps Reservation for confirmed holds. The second keeps Reservation for the click and adds Confirmed Reservation. The agent recommends the first, because members already hear "reservation" as a promise.
- **Choice and record test.** The person picks the first option. The record test passes for three reasons. Two options were weighed. Member emails and the monthly report depend on the name. DR-3 would otherwise be read the old way.

The person gave no write authority, so everything is delivered as suggestions:

```text
S1 glossary: Request. A member's online ask for a tool. Expires after 24 hours unless staff confirm it. Example: a Request made at 9pm and unconfirmed by 9pm the next day expires. Distinct from Reservation. Source: Reservation table expiry rule.
S2 glossary: Reservation. A staff-confirmed hold on a specific tool. Example: the front desk checks the shelf and confirms. Distinct from Request. Source: front desk.
S3 decision record DR-7: Requests and Reservations are separate. Alternative: Confirmed Reservation, rejected because members read Reservation as a promise. Consequences: member emails say "request expired", the monthly report counts the two separately, and renaming the code table is its own change. Refines DR-3.
S4 DR-3, append one line: "Refined by DR-7." The existing text is unchanged.
```

## Wrong turn and fallback

Faced with two meanings, an agent may write one blended definition, such as "Reservation: a hold on a tool, requested or confirmed." It reads as tidy, but it erases the very difference that caused the complaints. Test every draft definition against the diverging case. When a definition gives no single answer, split the term. When the person is not ready to choose, deliver both meanings as qualified entries marked unresolved, attach the diverging case and change nothing else.
