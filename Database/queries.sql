-- 1. View all chat history
SELECT * FROM public.chat_history;

-- 2. View the latest chats first
SELECT *
FROM public.chat_history
ORDER BY created_at DESC;

-- 3. Count total chat records
SELECT COUNT(*)
FROM public.chat_history;

-- 4. View specific columns
SELECT user_id, message, response
FROM public.chat_history;