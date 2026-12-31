package main

import (
	"context"
	"fmt"
	"log"

	alexein "github.com/Alexein-AI/sdk/go"
)

func main() {
	ctx := context.Background()
	client, err := alexein.New()
	if err != nil {
		log.Fatal(err)
	}
	alice, err := client.User("quickstart-alice")
	if err != nil {
		log.Fatal(err)
	}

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

	result, err := alice.Search(ctx, "Where does Alice live now?", nil)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(result.Context())
}
