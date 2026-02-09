import { writable } from 'svelte/store';

// Mock data for initial state
const initialFlashcards = [
    {
        id: 't1',
        topic: 'Technology',
        cards: [
            { id: 'c1', word: 'Artificial Intelligence', definition: 'The simulation of human intelligence processes by machines, especially computer systems.', example: 'AI is transforming the way we work.' },
            { id: 'c2', word: 'Machine Learning', definition: 'A branch of AI that focuses on building systems that learn from data.', example: 'Machine learning algorithms power recommendation engines.' }
        ]
    },
    {
        id: 't2',
        topic: 'Business',
        cards: [
            { id: 'c3', word: 'Entrepreneur', definition: 'A person who organizes and operates a business or businesses, taking on greater than normal financial risks in order to do so.', example: 'She is a successful entrepreneur in the fintech industry.' },
            { id: 'c4', word: 'Scalability', definition: 'The capacity to be changed in size or scale.', example: 'The startups potential for scalability attracted investors.' }
        ]
    }
];

function createFlashcardStore() {
    const { subscribe, set, update } = writable(initialFlashcards);

    return {
        subscribe,
        addTopic: (topic) => update(topics => [
            ...topics,
            { id: Date.now().toString(), topic, cards: [] }
        ]),
        removeTopic: (id) => update(topics => topics.filter(t => t.id !== id)),
        addCard: (topicId, word, definition, example) => update(topics => {
            return topics.map(t => {
                if (t.id === topicId) {
                    return {
                        ...t,
                        cards: [...t.cards, { id: Date.now().toString(), word, definition, example }]
                    };
                }
                return t;
            });
        }),
        removeCard: (topicId, cardId) => update(topics => {
            return topics.map(t => {
                if (t.id === topicId) {
                    return {
                        ...t,
                        cards: t.cards.filter(c => c.id !== cardId)
                    };
                }
                return t;
            });
        }),
        updateCard: (topicId, cardId, data) => update(topics => {
            return topics.map(t => {
                if (t.id === topicId) {
                    return {
                        ...t,
                        cards: t.cards.map(c => c.id === cardId ? { ...c, ...data } : c)
                    };
                }
                return t;
            });
        })
    };
}

export const flashcards = createFlashcardStore();
