# ChatGPT, Claude Chat and Cowork, Dot and Duet

Use this when a preference, project rule, memory, connection or permission in one of these apps needs setting up or fixing. Read the shared steps, then only the section for the app in question.

The facts below come from provider help pages reviewed on 28 December 2026. That is the date of the review, not the date the pages were published. They describe the product, not this person's account. Until someone has looked, call a control **documented**. Call it **observed** once it is seen on their screen, **verified** once a test shows its effect, **unavailable** once their screen or an administrator shows it is not offered for this account, plan or workspace, and **unknown** when neither a page nor a screen settles it. Write the date of the check beside each label.

For the coding clients, read [hosts.md](hosts.md).

## Find the right place first

Ask for the app, the account or workspace, and one example of what went wrong. Then match the reach of the rule to a place:

| The rule should apply | Put it in |
|---|---|
| Everywhere in this account | The account instruction field |
| Everywhere, but only for certain requests | The same field, starting with "When I ask for..." |
| In one body of work | That project's instructions |
| To one dot | That dot's behavior instructions |
| Just this once | The message itself, with no setting changed |

Usable wording:

- **Account:** "Use British spelling. Start with the answer, then give the reason."
- **Conditional:** "When I ask for a recipe, give metric amounts. For everything else, use whatever units I use."
- **Project:** "In this project, write to committee members formally and end with a list of decisions needed."

If the current text already says this and a fresh test follows it, change nothing.

## Change an instruction field safely

An instruction field lives inside the app, so the edit happens there. The person makes it on screen, or the assistant makes it only through a control that this app itself offers the assistant. When neither is possible, prepare the new text for the person to paste.

1. Agree on the exact change: the app, the account or project, the field, the old line and the new line. The person approves that edit before anything is copied or saved. Approval for undo is given here too, or asked for later.
2. Open the editor from the app's own settings, project or dot screen. If it isn't where expected, search the app's help. Do not guess a menu path.
3. Freeze the whole field. Copy all of its current text into a private note outside any shared, synced or published folder, with the date. If the field is empty, record that. This copy is the backup and the reference for every later check. Share only the relevant line with the assistant if the rest is personal.
4. Just before saving, reread the whole field and compare it with the frozen copy. If anything differs, stop and save nothing. Show the person only the lines that changed, leaving out personal text. Go on only with a fresh approval for a change that fits the field as it now stands, and freeze the new text first. Someone else's edit stays in place.
5. Save, reopen the editor and read the field back. The new line should be there and the rest should match the frozen copy.
6. Run the two tests below.

To undo, read the field back and compare it with the text you saved. If it still matches, restore the frozen copy. If it differs, stop as in step 4. Show the safe difference, and with fresh approval reverse only your line, leaving the other edits as they are.

## Test both sides

Start a new conversation for each test. Ask for ordinary work, because an assistant's description of its own instructions is only a clue.

| Rule | Should follow it | Should not follow it |
|---|---|---|
| Metric amounts for recipes | "Give me a pancake recipe." | "My shelf is 30 inches wide. How many 5 inch pots fit in a row?" |
| Formal tone in one project | Ask for a meeting notice inside the project | Ask for the same notice outside it |
| One dot asks before sending | Ask that dot to prepare a message to yourself | Ask another dot for a draft, and check its own instructions still decide |

A pass on the first test alone can hide a rule that has spread too far. A pass can also come from memory or a selected style, so check those before crediting the new line. If a test fails, use [locate.md](../playbooks/locate.md) to find what is winning.

## Choose the small fix

| Goal | Do this | This is a different action |
|---|---|---|
| Correct one preference | Edit its line | Resetting personalization or a dot |
| Start without the current discussion | Open a new conversation | Deleting memory |
| Remove one remembered fact | Use the app's memory control for that item, if shown | Clearing a chat |
| Stop access to one service | Change that connection | Writing "do not use it" in instructions |
| Recover a frozen window | Protect open work, then reopen the app | Resetting the account |

Removing a remembered item that the provider stores needs its own approval, naming the item and the account. Use only the app's own control for that item, on that account. If the app shows no way to remove a single item, record that as unavailable with the date and leave memory as it is. A reset of memory, personalization or the account removes more than was approved, so it is not a route here. A new instruction may change behavior while the old memory remains stored, so never report one as the other.

## ChatGPT

**Documented:** ChatGPT has [account instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions), [projects with their own guidance and sharing](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), and [memory](https://help.openai.com/en/articles/8590148-memory-faq). Inside a project, its instructions override the general ones.

**Check on screen:**

- The account instructions and, if a project is involved, that project's instructions.
- Who can open the project. Before adding personal details, assume members may see them unless the app shows otherwise.
- The project's actual memory mode. Do not promise that a project is separate from other chats until this has been seen.
- Attached files and connected apps, which can shape an answer without any instruction changing.

**Example:** Mina's account says "Keep answers short", but her Recipe Club project gives long ones. The project says "Explain every step in full." The project line wins there, so she changes it to "Give the steps briefly. Explain only the unusual ones." She tests one recipe in a new project chat and one question outside. Her account line stays as it was.

**False alarm:** an old project conversation stays wordy after the edit. Its earlier messages may still be steering it. Test a new conversation before editing again.

## Claude Chat and Cowork

**Documented:** Claude separates [personalization and project instructions](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features) from [chat search and memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context). Output style, project material, connectors and connected folders are further places to look.

**Check on screen:**

- Whether the person is in Chat or Cowork, and under which account.
- The selected output style, before blaming an instruction for tone.
- Whether older Cowork global instructions now appear in the account field. Compare the two texts before pasting anything back, or the same rule may appear twice.
- Which folder is connected and what access was granted. Connecting one folder says nothing about the others.

A working folder can outlast a Cowork session while its temporary working state disappears. Save needed results in the agreed folder, then open them there yourself before closing the session.

**Example:** Owen wants British spelling everywhere and a formal tone only for his allotment committee. Spelling goes in the account field. Tone goes in the committee project. A new chat outside the project should keep the spelling and lose the formality.

**False alarm:** a formal reply outside the project looks like a leaking rule, but a formal output style is selected. Change the style and leave the project alone.

## Dot

People may also say Dots or Little Q. Choose the exact dot and workspace before anything else, since another dot may be set up differently.

**Documented:** the [Dot guide](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) distinguishes context that comes from ChatGPT from memories the dot creates. OpenAI also has a [personalization walkthrough](https://developers.openai.com/training/walkthroughs/dots/personalize). Seeing a shared memory screen does not show that it controls every stored item.

**Check separately:** behavior instructions, approval wording, connected apps, proactive work, access to the local computer, and work done in the cloud. Permission for one does not cover the rest.

Approval wording to adapt:

> Prepare messages as drafts. Before sending, show me the recipient and full text, and wait for my yes. A yes covers that message only.

This tells the dot how to behave. It does not lock anything. If sending must be impossible, remove or narrow the connection where the app allows it. See [controls.md](../playbooks/controls.md).

**Example:** a dot starts unrequested trip plans. Check its proactive work setting first. If the person still wants reminders, narrow the instruction: "Remind me about trips I have booked. Do not plan new ones unless I ask." Test a request for a new plan too, which should still work.

**False alarm:** the dot asks before one message, so sending seems blocked. One polite pause shows behavior on that occasion, not a barrier.

To repair one preference, change that line in the dot's instructions and keep the dot as it is. A reset clears far more than the faulty line, so it has no part in this repair.

## Duet

**Documented:** the [Duet guide](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) describes shared Claude account context and separate access for the Mac app.

**Check on screen:** the account, the selected channel, visible projects, available skills and connectors, and any local override that is actually shown. Do not send someone looking for a separate Duet instruction editor unless one is visible.

A shared account setting has two ends. After changing it in Claude, test a new conversation in Claude and another in Duet. Warn the person beforehand that both may change. If the rule should affect Duet alone and no such control is visible, put it in the message or a suitable visible project, and say that a Duet-only setting is unknown.

**Example:** Duet cannot find a document on Priya's Mac, although her account is connected. She checks whether the task is running with Mac access or on the cloud computer. She then puts a harmless note containing the word "marmalade" in a folder she has approved and asks for that word. A correct answer verifies that one file through that route, not the whole Mac.

**False alarm:** the Mac app does not respond, so the account seems broken. Look at the window, protect unfinished work, then use the supported way to reopen the app if that is safe. Leave the account settings alone.

## Local, cloud and approvals

For any app that can act, ask where the work runs, what it can reach and which actions it must confirm. Test reading with a harmless file. Test an approval with a draft addressed to yourself, and stop at the confirmation. Actually sending it, connecting a service, sharing a project or scheduling work each needs clear permission.

Keep approval settings as they are when a test is refused. Report what was refused and who can change it, such as the person or a workspace administrator.

## When the app has changed

Keep one short private note per setting that matters:

> Claude Chat, personal account. Account field: British spelling. Seen and tested 28 December 2026. New chat followed it. Quoted American text stayed unchanged.

Recheck after an app update, an account or workspace change, a move between local and cloud, or a surprising result. Compare the live field with the note before changing it, because the difference may be someone's deliberate edit. [verify.md](../playbooks/verify.md) covers longer-term upkeep.

If the screen and this page disagree, trust the screen for what is available and the provider's current help for what it means. If neither answers the question, mark it unknown and name the one thing to look at next. Prepared text the person can paste is still useful.
