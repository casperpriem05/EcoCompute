import json
import re
from typing import Dict, Tuple

def estimate_tokens(text: str) -> int:
    """
    Estimate token count using OpenAI's rule of thumb: 1 token ≈ 4 characters.
    
    Args:
        text (str): Text to count tokens for
        
    Returns:
        int: Estimated token count
    """
    if not text:
        return 0
    
    # Remove extra whitespace and normalize
    text = re.sub(r'\s+', ' ', text.strip())
    
    return max(1, len(text) // 4)

def calculate_queries(json_file_path: str) -> Dict[str, int]:
    """
    Calculate total queries and tokens from ChatGPT conversation export JSON.
    
    Args:
        json_file_path (str): Path to the conversations.json file
        
    Returns:
        Dict containing:
        - total_queries: Total number of user queries
        - total_tokens_in: Total estimated input tokens
        - total_tokens_out: Total estimated output tokens
    """
    
    with open(json_file_path, 'r', encoding='utf-8') as file:
        conversations = json.load(file)
    
    total_conversations = len(conversations)
    total_queries = 0
    total_tokens_in = 0
    total_tokens_out = 0
    
    print(f"Processing {total_conversations} conversations...")
    
    for i, conversation in enumerate(conversations):
        if i % 1000 == 0: # for large files
            print(f"Processed {i}/{total_conversations} conversations")
            
        queries, tokens_in, tokens_out = count_queries_and_tokens_in_conversation(conversation)
        total_queries += queries
        total_tokens_in += tokens_in
        total_tokens_out += tokens_out
    
    results = {
        'total_queries': total_queries,
        'total_tokens_in': total_tokens_in,
        'total_tokens_out': total_tokens_out
    }
    
    return results

def count_queries_and_tokens_in_conversation(conversation: Dict) -> Tuple[int, int, int]:
    """
    Count queries and estimate tokens in a single conversation.
    
    Args:
        conversation (Dict): Single conversation object from the JSON
        
    Returns:
        Tuple of (queries_count, tokens_in, tokens_out)
    """
    mapping = conversation.get('mapping', {})
    user_query_count = 0
    tokens_in = 0
    tokens_out = 0
    
    # Iterate through all nodes in the mapping
    for node_id, node_data in mapping.items():
        message = node_data.get('message')
        if message:
            author_role = message.get('author', {}).get('role')
            content = message.get('content', {})
            
            if content and content.get('parts'):
                parts = content.get('parts', [])
                text_content = ' '.join(part for part in parts if isinstance(part, str) and part.strip())
                
                if text_content:
                    tokens = estimate_tokens(text_content)
                    
                    if author_role == 'user':
                        user_query_count += 1
                        tokens_in += tokens
                    elif author_role == 'assistant':
                        tokens_out += tokens
    
    return user_query_count, tokens_in, tokens_out

def print_query_statistics(results: Dict[str, int]) -> None:
    """
    Print formatted statistics from the query calculation results.
    
    Args:
        results (Dict): Results from calculate_queries function
    """
    print("\n" + "="*50)
    print("CHATGPT QUERY & TOKEN STATISTICS")
    print("="*50)
    
    print(f"Total Queries: {results['total_queries']:,}")
    print(f"Total Tokens In: {results['total_tokens_in']:,}")
    print(f"Total Tokens Out: {results['total_tokens_out']:,}")
    
    total_tokens = results['total_tokens_in'] + results['total_tokens_out']
    print(f"Total Tokens: {total_tokens:,}")
    
    if results['total_queries'] > 0:
        avg_tokens_per_query = total_tokens / results['total_queries']
        print(f"Average Tokens per Query: {avg_tokens_per_query:.1f}")
    
    print("\nToken Ratio:")
    print(f"Input/Output Ratio: {results['total_tokens_in']}/{results['total_tokens_out']}")
    
    if results['total_tokens_out'] > 0:
        ratio = results['total_tokens_in'] / results['total_tokens_out']
        print(f"Input to Output Ratio: {ratio:.2f}")

def main():
    """
    Main function to run the query calculation analysis.
    """
    json_file_path = "conversations.json"
    
    try:
        print("Starting query calculation...")
        results = calculate_queries(json_file_path)
        print_query_statistics(results)
        
    except FileNotFoundError:
        print(f"Error: Could not find '{json_file_path}'")
        print("Make sure the conversations.json file is in the current directory.")
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format - {e}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
