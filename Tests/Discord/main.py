import requests
import json

def main():
    token = "XXX";
    channelId = "XXX";
    messageAPI = f"https://discord.com/api/v9/channels/{channelId}/messages?limit=100"

    resp = requests.get(messageAPI, headers={"Authorization":  token})
    respJson = json.loads(resp.text)
    for message in respJson:
        print(f"id: {message['id']}")
        print(f"\ttype: {message['type']}")
        print(f"\tcontent: {message['content']}")
        print(f"\ttimestamp: {message['timestamp']}")
        print(f"\tedited timestamp: {message['edited_timestamp']}")
        print("\tauthor info:")
        print(f"\t\tid: {message['author']['id']}")
        print(f"\t\tuser name: {message['author']['username']}")
        print(f"\t\tglobal name: {message['author']['global_name']}")
        print(f"\t\tavatar: {message['author']['avatar']}")
        if message["attachments"]:
            print("\tattachments info:" )
        for attachment in message["attachments"]:
            print(f"\t\tid: {attachment['id']}")
            print(f"\t\tfile name: {attachment['filename']}")
            print(f"\t\tsize: {attachment['size']}")
            print(f"\t\tcontent type: {attachment['content_type']}")
            print(f"\t\turl: {attachment['url']}")


if __name__ == "__main__":
    main()