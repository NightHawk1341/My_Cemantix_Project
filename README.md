# My_Cemantix_Project

This project is a Python-based tool for exploring semantic vector spaces using pre-trained word embeddings. It includes a custom implementation of a semantic guessing game (inspired by Cemantix), as well as tools for performing vector arithmetic to solve linguistic analogies.

# Word Embedding Explorer & Cemantix Clone

This project is a Python-based tool for exploring semantic vector spaces using pre-trained word embeddings. It includes a custom implementation of a semantic guessing game (inspired by Cemantix), as well as tools for performing vector arithmetic to solve linguistic analogies.

## Features

### 1. Semantic Similarity

The script calculates cosine similarity to return the top $k$ words that are semantically closest to your query.

### 2. Vector Analogies

Perform arithmetic on word vectors to solve analogies in the form of `A - B + C = ?`.
* *Example:* `Paris - France + Italy = Rome`
* *Example:* `King - Man + Woman = Queen`


### 3. Cemantix-style Game

A command-line game where the player attempts to guess a secret word selected from the vocabulary.
* **Semantic Feedback:** Instead of spelling hints, the game provides the cosine similarity score between player's guess and the secret word.
* **Ranking:** Tells a player the rank of their guess (e.g., "This is the 50th closest word to the target").
* **Hints:** Players can type `!indice` to reveal the next closest word to the target to help narrow down the semantic field.

## Setup & Configuration

### 1. Word Vectors

You need a pre-trained word embedding file in text format. The file should have a header line containing the vocabulary size and vector dimension (e.g., `10000 50`), followed by lines containing the word and its vector values.

### 2. Path Configuration

Before running the script, open main.py (or the script file) and locate the if __name__ == "__main__": block. Update the filename variable to point to your local vector file:

`if __name__ == "__main__":
    # Update this path to your local vector file
    filename = "./path/to/your/vecs50.txt"`

### 3. Usage

Run the script via the terminal:

`python main.py`

## Flow of Execution:

1. Cosine Test: The script first verifies the mathematical accuracy of the similarity function.

2. The Game: The Cemantix game starts immediately. Follow the on-screen prompts to guess the secret word.

3. Explorer Mode: After the game concludes, the script enters an interactive loop for querying the vector space.

## Explorer Mode Commands:

* **Single Word**: Type a single word (e.g., apple) to see the list of most similar words.

* **Three Words**: Type three words separated by spaces (e.g., king man woman) to solve the analogy: Word1 - Word2 + Word3.

## Technical Implementation

**Vector Loading**: Efficiently parses text-based embedding files into a PyTorch tensor.

**Cosine Similarity**: Includes both a manual mathematical implementation (for verification) and utilizes torch.cosine_similarity for vectorized operations.

**Filtering**: The game logic includes filters to ensure the secret word is a valid, common lower-case word (excluding special tokens or extremely short words).

