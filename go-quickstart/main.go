// Give one app user a memory and ask it a question: add what they said, search it, and print
// what memory found, laid out for a prompt.
package main

import (
	"context"
	"fmt"
	"log"

	alexein "github.com/Alexein-AI/sdk/go"
)

func main() {
	ctx := context.Background()
	client, err := alexein.New() // reads ALEXEIN_API_KEY
	if err != nil {
		log.Fatal(err)
	}
	alice, err := client.User("quickstart-alice") // your own id for one of your app users
	if err != nil {
		log.Fatal(err)
	}

	// 1. Add what Alice said. Wait returns once it can be searched. The same ID on the next run
	//    edits this item instead of adding a copy.
	_, err = alice.Add(ctx, "I just moved to Lisbon from Berlin for the new job at Acme.", &alexein.AddOptions{
		ID:      "msg-001",
		Session: "onboarding",
		Role:    "user",
		Author:  &alexein.Author{Name: "Alice Chen", Self: true},
		Wait:    true,
	})
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("Added one message for quickstart-alice.")
	fmt.Println()

	// 2. Ask about it. Context() is the answer laid out for a prompt.
	result, err := alice.Search(ctx, "Where does Alice live now?", nil)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(result.Context())
}
