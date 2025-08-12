BEGIN;

SET client_encoding = 'LATIN1';
CREATE EXTENSION vector;

CREATE TYPE message_type_enum AS ENUM ('user', 'llm');


CREATE TABLE IF NOT EXISTS users (
    user_id uuid NOT NULL PRIMARY KEY;
    user_name text NOT NULL;
    email text NOT NULL;
    password text NOT NULL;
);

CREATE TABLE IF NOT EXISTS conversations (
    conversation_id uuid NOT NULL PRIMARY KEY,
    user_id uuid NOT NULL REFERENCES users (user_id),
    start_time timestamp NOT NULL,
    end_time timestamp NOT NULL,
);

CREATE TABLE IF NOT EXISTS messages (
    message_id uuid NOT NULL PRIMARY KEY,
    conversation_id uuid NOT NULL REFERENCES conversations (conversation_id),
    user_id uuid NOT NULL REFERENCES users (user_id),
    timestamp_msg timestamp NOT NULL,
    message_order integer NOT NULL,
    message_type message_type_enum NOT NULL,
    message text NOT NULL,
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_conversations_user_id ON conversations(user_id);
CREATE INDEX IF NOT EXISTS idx_messages_conversation_id ON messages(conversation_id);
CREATE INDEX IF NOT EXISTS idx_messages_user_id ON messages(user_id);
