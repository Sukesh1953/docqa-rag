# PRD: docqa-rag

## Problem
A person who buys a defective product, or is cheated by an online seller, 
wants to know their rights under Indian consumer law. The Consumer Protection 
Act, 2019 is long, formal and organised by chapters and numbered sections, so 
ordinary readers can't quickly find which section applies to them or which 
forum to approach. Keyword search in a PDF misses answers when the user's 
words differ from the legal wording (for example "refund" vs "replacement or 
return of price"), and a general chatbot may invent section numbers.

## Goal
A user asks a plain-language question and gets a short answer grounded only 
in the Act and its rules, with the section numbers it came from, so they can 
verify the answer in the original text.

## Users
Ordinary consumers in India with no legal background, and students learning 
consumer law who need quick, verifiable answers.

## Non-goals
- No legal advice or case-outcome predictions.
- No case-law or court-judgment search.
- No user accounts or chat history storage.
- No languages other than English in version 1.

## Success metrics
Measured on a 30-question test set written from the Act, with known answers:
- The correct section appears in the top 5 retrieved chunks for at least X% 
  of questions (retrieval hit-rate).
- Faithfulness (answer is supported by retrieved text) of at least Y on the 
  Ragas metric.
- Every answer contains at least one section citation.
- Targets X and Y are set after the baseline run, then improved with hybrid 
  search and reranking, and both before and after numbers are reported.

## Risks
- The model invents a section number or states something not in the Act. 
  Mitigation: answer only from retrieved text, refuse when nothing relevant 
  is found, and measure faithfulness.
- PDF text extraction mangles numbering, tables or amendments, so chunks 
  lose their section labels. Mitigation: inspect extracted text and split 
  by section.
- Users treat answers as legal advice. Mitigation: a visible disclaimer in 
  the app and README.
- The Act may have been amended after the version we use. Mitigation: state 
  the document version and date in the app.

## Source documents
Consumer Protection Act, 2019 and its 2020 rules, from India Code.